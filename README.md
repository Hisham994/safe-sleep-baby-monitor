# Safe Sleep Baby Monitor

An IoT-based baby room monitoring project developed as part of a university software engineering course.

The system uses a Seeed Wio Terminal to collect environmental sensor readings and transmit them to a Python backend through MQTT. The backend evaluates readings against configurable thresholds and generates alerts when environmental conditions exceed the defined limits.

## Features

- Temperature monitoring using a DHT11 sensor.
- Light monitoring using the Wio Terminal's built-in light sensor.
- Loudness monitoring using an analog sensor.
- MQTT communication through the HiveMQ broker.
- Configurable environmental thresholds using YAML.
- Detection of abnormal sensor readings.
- Alert generation and JSON-based storage.
- MQTT reconnection handling.

## Technologies

- **Programming:** Python, C++
- **Hardware:** Seeed Wio Terminal, DHT11 and analog sensors
- **Communication:** MQTT, HiveMQ
- **Backend:** Python, PyYAML, Paho MQTT
- **Data storage:** JSON
- **Development tools:** VS Code, Arduino CLI, Git

## System Architecture

The system consists of four main components:

```mermaid
flowchart TD
    A["Wio Terminal<br/>Temperature, Light and Loudness Sensors"]
    B["HiveMQ MQTT Broker"]
    C["Python MQTT Subscriber"]
    D["Threshold Checker"]
    E["YAML Configuration<br/>Sensor Thresholds"]
    F["Alert Handler"]
    G[("JSON Alert Storage")]

    A -->|Sensor readings| B
    B -->|MQTT messages| C
    C --> D
    E -->|Threshold settings| D
    D -->|Abnormal readings| F
    F --> G

    ```

The Wio Terminal collects sensor readings and publishes them through MQTT. The Python backend checks incoming readings against configurable thresholds and stores alerts in JSON format.

## Project Structure

```text
safe-sleep-baby/
├── backend/
│   ├── alert.py
│   ├── app.py
│   ├── data_storage_json.py
│   ├── settings.yaml
│   ├── subscriber.py
│   └── alerts.json
├── firmware/
│   └── arduino/
│       └── arduino.ino
├── frontend/
├── alerts.json
├── requirements.txt
└── README.md
```

## Configuration

Sensor thresholds are configured in `backend/settings.yaml`.

Current default thresholds:

| Sensor | Threshold |
|---|---|
| Temperature | 18–24 °C |
| Light | Maximum 50 lux |
| Loudness | Maximum 40 dB |

The system uses three consecutive out-of-range readings as its alert threshold.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd safe-sleep-baby
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the hardware

- Connect the Wio Terminal.
- Connect the DHT11 sensor to D0.
- Connect the loudness sensor to the appropriate Grove port.
- Use the built-in light sensor.

### 4. Configure Wi-Fi

Update the Wi-Fi placeholders in `firmware/arduino/arduino.ino` with your local network credentials. Do not commit real credentials.

### 5. Upload the firmware

Use Arduino CLI or the VS Code Arduino extension to compile and upload the firmware to the Wio Terminal.

### 6. Start the backend

From the `backend` directory:

```bash
python subscriber.py
```

The backend connects to HiveMQ and listens for incoming sensor readings.

## Project Context

Developed as a collaborative university project focused on software engineering, IoT integration, sensor communication, backend development and environmental monitoring.

## Current Implementation

The repository contains the sensor firmware and Python MQTT backend. The frontend directory is currently reserved for future development.