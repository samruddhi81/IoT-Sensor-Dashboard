import requests
# Use your local Flask server address.

# To find your Flask server address:
# 1. Run your Flask application using: python app.py
# 2. Check the terminal for the "Running on" address.
# 3. Copy the address shown (usually http://127.0.0.1:5000).
# 4. Add /sensor at the end to get the API endpoint.
# Example: http://127.0.0.1:5000/sensor

url = "http://127.0.0.1:5000/sensor"
sensor_data = {
    "temperature": 30,
    "humidity": 70.0
}

response = requests.post(url, json=sensor_data)

print("Server Response:", response.text)
print("Status Code:", response.status_code)
