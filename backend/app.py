from flask import Flask, request, jsonify
import torch
import torch.nn as nn

app = Flask(__name__)

# Define DummyWasteModel so torch.load works
class DummyWasteModel(nn.Module):
    def __init__(self):
        super(DummyWasteModel, self).__init__()
    def forward(self, x):
        return "plastic"

# Load the model
model = torch.load("backend/frontend/models/trained_model.pt", weights_only=False)

@app.route('/predict', methods=['POST'])
def predict():
    # In a real app, you'd process the image here
    waste_type = model(None)
    return jsonify({'waste_type': waste_type})

@app.route('/')
def home():
    return 'Smart Waste Management API is running!'

if __name__ == '__main__':
    app.run(debug=True)
