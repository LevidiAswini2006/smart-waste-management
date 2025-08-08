import torch
import torch.nn as nn

class DummyWasteModel(nn.Module):
    def __init__(self):
        super(DummyWasteModel, self).__init__()

    def forward(self, x):
        return "plastic"

model = DummyWasteModel()
torch.save(model, "models/trained_model.pt")
print("Dummy model saved!")
