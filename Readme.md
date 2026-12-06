# 🔌IoT Sensor Monitoring Dashboard

A locally hosted IoT Sensor Monitoring Dashboard built using **Python, Flask, SQLite, HTML, CSS, and JavaScript**.

The dashboard displays temperature and humidity readings, monitors sensor status, identifies abnormal environmental conditions, and stores historical sensor readings in a SQLite database.

## 🧩 Project Overview

This project demonstrates how sensor data can be received, stored, processed, and displayed through a web-based dashboard.

The Flask backend provides API endpoints for receiving and retrieving sensor readings. SQLite stores the readings, while JavaScript fetches the latest data and updates the dashboard automatically.

## Features

- Real-time-style temperature and humidity monitoring through periodic updates
- Flask backend for handling sensor data
- SQLite database for storing sensor readings
- Automatic dashboard updates every 5 seconds
- Temperature and humidity status alerts
- Sensor online/offline status display
- Last updated timestamp
- Recent sensor readings displayed in a table
- Responsive dashboard layout for desktop and mobile screens
- Local sensor-data testing using Python

## Dashboard Screenshots

### 1. Dashboard Overview

Displays current temperature, humidity, sensor status, and last updated time.

![Dashboard Overview](screenshots/dashboard-overview.png)

### 2. Recent Sensor Readings

Displays the recorded sensor readings along with their timestamps.

![Recent Sensor Readings](screenshots/sensor-readings.png)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework and API |
| SQLite | Sensor data storage |
| HTML | Dashboard structure |
| CSS | Styling and responsive layout |
| JavaScript | Dynamic updates and API requests |
| Requests | Sending test sensor data |

## Project Structure

```text
IoT-Sensor-Dashboard/
│
├── app.py
├── test_sensor.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── dashboard-overview.png
│   └── sensor-readings.png
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```
```text

## System Architecture

ESP32 + DHT22 Sensor
        |
        | Wi-Fi
        v
Local Flask Server
        |
        | HTTP POST /sensor
        v
SQLite Database
        |
        | GET /sensor
        | GET /readings
        v
JavaScript Fetch API
        |
        v
Web Dashboard
```

The dashboard can also be tested without physical hardware using the Python test script.

## Sensor Alert Conditions

The dashboard uses the following conditions:

| Parameter | Condition | Status |
|---|---|---|
| Temperature | Below 40°C | Normal |
| Temperature | 40°C or above | High Temperature Warning |
| Humidity | Below 30% | Low Humidity |
| Humidity | 30%–60% | Normal Humidity |
| Humidity | Above 60% | High Humidity |

These are demonstration thresholds and can be adjusted according to the application.

## Local Setup and Installation

### 1. Download the project

Download the repository as a ZIP file from GitHub and extract it on your computer.

### 2. Open the project folder

Open the extracted `IoT-Sensor-Dashboard` folder in VS Code.

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask application

```bash
python app.py
```

### 6. Open the dashboard

Visit:

```text
http://127.0.0.1:5000
```

## 🧪 Testing Sensor Data

The project includes `test_sensor.py` to simulate sensor readings without requiring a physical ESP32 or DHT22 sensor.

Keep the Flask application running. Open another terminal in the project folder and execute:

```bash
python test_sensor.py
```

The test script sends temperature and humidity values to the Flask server using an HTTP POST request.

The dashboard retrieves the latest readings and updates automatically.

You can modify the temperature and humidity values in `test_sensor.py` to test different alert conditions.

## Connecting an ESP32 Sensor to the Local Dashboard

The dashboard is designed to receive sensor readings from an ESP32 through the local Wi-Fi network.

The connection procedure is:

1. Connect the computer and ESP32 to the same reachable Wi-Fi network.
2. Run the Flask application so it listens on the network interface.
3. Find the computer's local IP address using `ipconfig` on Windows.
4. Configure the ESP32 to send an HTTP POST request to:

```text
http://COMPUTER_LOCAL_IP:5000/sensor
```

5. Send sensor readings in JSON format:

```json
{
    "temperature": 28.5,
    "humidity": 55.0
}
```

6. Flask receives the readings and stores them in SQLite.
7. JavaScript retrieves the latest data and updates the dashboard.

**Note:** The dashboard and its local test script have been tested locally. The direct ESP32-to-local-Flask connection procedure is documented as the intended integration method, but end-to-end ESP32 connectivity has not yet been verified.

**Hardware Implementation:**  
For the ESP32 hardware and sensor-side implementation related to this project, please refer to my [ESP32-Embedded-Systems Repository](https://github.com/samruddhi81/ESP32-Embedded-Systems).

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/sensor` | Receives sensor readings |
| GET | `/sensor` | Retrieves the latest sensor reading |
| GET | `/readings` | Retrieves recent sensor readings |

## Current Project Status

- Flask backend implemented
- SQLite database integration implemented
- Dashboard frontend implemented
- Temperature and humidity alerts implemented
- Automatic dashboard updates implemented
- Local sensor-data testing implemented
- ESP32 local network integration procedure documented; hardware-to-dashboard connection not yet verified

## Important Notes

- This project is designed for local hosting.
- It does not depend on Render or another cloud hosting service.
- Sensor readings are stored in a local SQLite database.
- The database file is generated locally and is excluded from GitHub.
- Physical ESP32 hardware integration has not yet been verified.

## Skills Demonstrated

- Python programming
- Flask web development
- REST API fundamentals
- SQLite database management
- HTML and CSS
- JavaScript DOM manipulation
- Fetch API and asynchronous JavaScript
- JSON data handling
- IoT system architecture
- Sensor data monitoring and alert handling
---
