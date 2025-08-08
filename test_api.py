import requests

response = requests.post('http://localhost:5000/predict')
print('API response:', response.json())
