# test_load_model.py
import torch
import torch.nn as nn

# Define DummyWasteModel so torch.load can find it
class DummyWasteModel(nn.Module):
    def __init__(self):
        super(DummyWasteModel, self).__init__()
    def forward(self, x):
        return "plastic"

# Load the saved dummy model
model = torch.load("backend/frontend/models/trained_model.pt", weights_only=False)

# Test the model
result = model(None)  # Input can be anything, model always returns "plastic"
print("Model output:", result)
