import os
import torch
import torch.nn as nn
import torch.optim as optim
from pathlib import Path
from PIL import Image
import torchvision.transforms.functional as TF
from torchvision.transforms import InterpolationMode
from torch.utils.data import Dataset, DataLoader
from torchvision.models import resnet18

# ==========================================
# 1. CONFIGURATION
# ==========================================
# Update this if your dataset is located elsewhere in the container
DATASET_ROOT = './USOD10k' 
BATCH_SIZE = 16
EPOCHS = 50
LEARNING_RATE = 1e-4
IMAGE_SIZE = 224

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ==========================================
# 2. ROBUST DATA PIPELINE
# ==========================================
class USOD10kDataset(Dataset):
    def __init__(self, root_dir, split='TR', size=IMAGE_SIZE):
        self.root = Path(root_dir) / split
        self.size = size
        
        self.rgb_dir = self.root / 'RGB'
        self.depth_dir = self.root / 'depth'
        self.gt_dir = self.root / 'GT'
        
        if not self.rgb_dir.exists():
            raise FileNotFoundError(f"Directory not found: {self.rgb_dir}")
            
        self.rgb_files = [
            f for f in os.listdir(self.rgb_dir) 
            if f.lower().endswith(('.png', '.jpg', '.jpeg'))
        ]

    def _find_match(self, directory, stem):
        for ext in ['.png', '.jpg', '.jpeg']:
            candidate = directory / f"{stem}{ext}"
            if candidate.exists(): return candidate
        raise FileNotFoundError(f"Missing corresponding file for stem '{stem}' in {directory}")

    def __len__(self):
        return len(self.rgb_files)

    def __getitem__(self, idx):
        rgb_filename = self.rgb_files[idx]
        stem = Path(rgb_filename).stem
        
        rgb_path = self.rgb_dir / rgb_filename
        depth_path = self._find_match(self.depth_dir, stem)
        gt_path = self._find_match(self.gt_dir, stem)
        
        rgb = Image.open(rgb_path).convert('RGB')
        depth = Image.open(depth_path).convert('L')
        gt = Image.open(gt_path).convert('L')
        
        sz = (self.size, self.size)
        rgb = TF.to_tensor(TF.resize(rgb, sz))
        depth = TF.to_tensor(TF.resize(depth, sz))
        
        # Binarize GT cleanly
        gt_tensor = TF.to_tensor(TF.resize(gt, sz, InterpolationMode.NEAREST))
        gt = (gt_tensor > 0.5).float() 
        
        rgb = TF.normalize(rgb, mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        
        return rgb, depth, gt

# ==========================================
# 3. U-NET FUSION ARCHITECTURE
# ==========================================
class MultiModalFusionNet(nn.Module):
    def __init__(self):
        super().__init__()
        
        self.rgb_net = resnet18(weights=None)
        
        self.depth_net = resnet18(weights=None)
        self.depth_net.conv1 = nn.Conv2d(1, 64, kernel_size=7, stride=2, padding=3, bias=False)

        self.fuse_layer1 = nn.Conv2d(64 + 64, 64, kernel_size=1)
        self.fuse_layer2 = nn.Conv2d(128 + 128, 128, kernel_size=1)
        self.fuse_layer3 = nn.Conv2d(256 + 256, 256, kernel_size=1)
        self.fuse_layer4 = nn.Conv2d(512 + 512, 512, kernel_size=1)

        self.upconv4 = nn.ConvTranspose2d(512, 256, kernel_size=2, stride=2)
        self.dec_conv4 = self._make_dec_block(512, 256)

        self.upconv3 = nn.ConvTranspose2d(256, 128, kernel_size=2, stride=2)
        self.dec_conv3 = self._make_dec_block(256, 128)

        self.upconv2 = nn.ConvTranspose2d(128, 64, kernel_size=2, stride=2)
        self.dec_conv2 = self._make_dec_block(128, 64)

        self.upconv1 = nn.ConvTranspose2d(64, 64, kernel_size=2, stride=2)
        self.dec_conv1 = self._make_dec_block(64, 32)
        
        self.final_upconv = nn.ConvTranspose2d(32, 16, kernel_size=2, stride=2)
        self.final_conv = nn.Conv2d(16, 1, kernel_size=1) # Logits output

        self._initialize_weights()

    def _make_dec_block(self, in_channels, out_channels):
        return nn.Sequential(
            nn.Conv2d(in_channels, out_channels, kernel_size=3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_channels, out_channels, kernel_size=3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True)
        )

    def _initialize_weights(self):
        for m in self.modules():
            if isinstance(m, (nn.Conv2d, nn.ConvTranspose2d)):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
            elif isinstance(m, nn.BatchNorm2d):
                nn.init.constant_(m.weight, 1)
                nn.init.constant_(m.bias, 0)

    def _forward_encoder(self, x, net):
        x = net.maxpool(net.relu(net.bn1(net.conv1(x))))
        l1 = net.layer1(x)
        l2 = net.layer2(l1)
        l3 = net.layer3(l2)
        l4 = net.layer4(l3)
        return l1, l2, l3, l4

    def forward(self, rgb, depth):
        rgb_l1, rgb_l2, rgb_l3, rgb_l4 = self._forward_encoder(rgb, self.rgb_net)
        dep_l1, dep_l2, dep_l3, dep_l4 = self._forward_encoder(depth, self.depth_net)

        f1 = self.fuse_layer1(torch.cat([rgb_l1, dep_l1], dim=1))
        f2 = self.fuse_layer2(torch.cat([rgb_l2, dep_l2], dim=1))
        f3 = self.fuse_layer3(torch.cat([rgb_l3, dep_l3], dim=1))
        f4 = self.fuse_layer4(torch.cat([rgb_l4, dep_l4], dim=1))

        d4 = self.dec_conv4(torch.cat([self.upconv4(f4), f3], dim=1))
        d3 = self.dec_conv3(torch.cat([self.upconv3(d4), f2], dim=1))
        d2 = self.dec_conv2(torch.cat([self.upconv2(d3), f1], dim=1))
        d1 = self.dec_conv1(self.upconv1(d2))

        return self.final_conv(self.final_upconv(d1))

# ==========================================
# 4. EXECUTION PIPELINE
# ==========================================
if __name__ == "__main__":
    print(f"Using device: {device}")
    
    train_dataset = USOD10kDataset(root_dir=DATASET_ROOT, split='TR')
    val_dataset = USOD10kDataset(root_dir=DATASET_ROOT, split='VAL')

    # pin_memory=True and num_workers accelerate data transfer to the GPU
    # In Docker, ensure --shm-size=8g is set if you increase num_workers > 0
    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True, pin_memory=True, num_workers=4)
    val_loader = DataLoader(val_dataset, batch_size=BATCH_SIZE, shuffle=False, pin_memory=True, num_workers=4)

    model = MultiModalFusionNet().to(device)
    
    print("Compiling model via Triton (takes a moment)...")
    optimized_model = torch.compile(model) 

    optimizer = optim.AdamW(optimized_model.parameters(), lr=LEARNING_RATE, weight_decay=1e-4)
    criterion = nn.BCEWithLogitsLoss()

    for epoch in range(EPOCHS):
        optimized_model.train()
        train_loss = 0.0
        
        for i, (rgb, depth, gt) in enumerate(train_loader):
            rgb, depth, gt = rgb.to(device), depth.to(device), gt.to(device)
            
            optimizer.zero_grad(set_to_none=True)
            
            with torch.amp.autocast('cuda', dtype=torch.bfloat16):
                outputs = optimized_model(rgb, depth)
                loss = criterion(outputs, gt)
            
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item()
            
            if i % 50 == 0:
                print(f"Epoch [{epoch+1}/{EPOCHS}] | Batch [{i}/{len(train_loader)}] | Loss: {loss.item():.4f}")
                
        avg_train_loss = train_loss / len(train_loader)
        
        optimized_model.eval()
        val_loss = 0.0
        
        with torch.no_grad():
            for rgb, depth, gt in val_loader:
                rgb, depth, gt = rgb.to(device), depth.to(device), gt.to(device)
                
                with torch.amp.autocast('cuda', dtype=torch.bfloat16):
                    outputs = optimized_model(rgb, depth)
                    loss = criterion(outputs, gt)
                    
                val_loss += loss.item()
                
        avg_val_loss = val_loss / len(val_loader)
        print(f"--- Epoch {epoch+1} Summary | Train Loss: {avg_train_loss:.4f} | Val Loss: {avg_val_loss:.4f} ---")
        torch.save(model.state_dict(), "model.pth")