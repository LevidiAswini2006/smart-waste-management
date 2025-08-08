# create_dummy_model.py
import torch
import torch.nn as nn

# Dummy model that returns a constant waste type
class DummyWasteModel(nn.Module):
    def __init__(self):
        super(DummyWasteModel, self).__init__()

    def forward(self, x):
        return "plastic"  # Always returns "plastic"

# Save model
model = DummyWasteModel()
torch.save(model, "backend/frontend/models/trained_model.pt")
print("Dummy model saved!")
