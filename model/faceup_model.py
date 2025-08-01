import torch.nn as nn

class FaceUpscaler(nn.Module):
    def __init__(self):
        super().__init__()
        # TODO: Replace this with real model layers
        self.upsample = nn.Upsample(scale_factor=4, mode="bilinear")
        
    def forward(self, x):
        return self.upsample(x)