import requests

url = "http://127.0.0.1:5000/sensor"
sensor_data = {
    "temperature": 30,
    "humidity": 70.0
}

response = requests.post(url, json=sensor_data)

print("Server Response:", response.text)
print("Status Code:", response.status_code)