import torch
import time

print("Torch:", torch.__version__)
print("CUDA:", torch.version.cuda)
print("GPU:", torch.cuda.get_device_name(0))

# Device test
device = "cuda" if torch.cuda.is_available() else "cpu"

# Simple compute test
x = torch.randn(2000, 2000).to(device)
y = torch.randn(2000, 2000).to(device)

start = time.time()
z = torch.matmul(x, y)
torch.cuda.synchronize()
end = time.time()

print("Output shape:", z.shape)
print("Time taken:", end - start)
