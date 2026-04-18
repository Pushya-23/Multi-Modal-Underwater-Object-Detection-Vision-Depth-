from train import MultiModalFusionNet
import torch

model = MultiModalFusionNet().cuda()

rgb = torch.randn(2, 3, 224, 224).cuda()
depth = torch.randn(2, 1, 224, 224).cuda()

out = model(rgb, depth)

print("Output shape:", out.shape)
