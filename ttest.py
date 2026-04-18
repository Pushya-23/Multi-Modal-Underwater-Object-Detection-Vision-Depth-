import torch

x = torch.randn(1024, 1024).cuda()

with torch.amp.autocast('cuda', dtype=torch.bfloat16):
    y = torch.matmul(x, x)

print("Mixed precision works:", y.shape)
