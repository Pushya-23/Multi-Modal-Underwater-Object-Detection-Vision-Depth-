from flask import Flask, render_template, request
import torch
from PIL import Image
import torchvision.transforms.functional as TF
import numpy as np
import os
from train import MultiModalFusionNet

app = Flask(__name__)

device = "cuda" if torch.cuda.is_available() else "cpu"

# Load model
model = MultiModalFusionNet().to(device)
model.load_state_dict(torch.load("model.pth", map_location=device))
model.eval()

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "static"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]

        if file:
            img_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(img_path)

            # Load image
            img = Image.open(img_path).convert("RGB")
            img = TF.resize(img, (224, 224))
            rgb = TF.to_tensor(img)

            # Dummy depth (since user uploads only RGB)
            depth = torch.mean(rgb, dim=0, keepdim=True)

            rgb = TF.normalize(rgb, [0.485,0.456,0.406],[0.229,0.224,0.225])

            rgb = rgb.unsqueeze(0).to(device)
            depth = depth.unsqueeze(0).to(device)

            with torch.no_grad():
                pred = torch.sigmoid(model(rgb, depth))

            pred = pred.squeeze().cpu().numpy()

            # Save mask
            mask = (pred > 0.5).astype(np.uint8) * 255
            mask_img = Image.fromarray(mask)

            output_path = os.path.join(OUTPUT_FOLDER, "output.png")
            mask_img.save(output_path)

            return render_template("index.html", input_img=img_path, output_img=output_path)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)