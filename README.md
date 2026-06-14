# IoT-Enabled Smart Agriculture Monitoring System

## Project Overview

The IoT-Enabled Smart Agriculture Monitoring System is a smart farming solution that monitors important environmental parameters such as soil moisture, temperature, humidity, and light intensity in real time. The system helps farmers make better irrigation decisions, reduce water wastage, and improve crop productivity.

This project demonstrates the use of IoT technologies, sensor integration, automation, cloud monitoring, and data logging using ESP32, Wokwi simulation, Python, MQTT, and ThingSpeak.

---

## Problem Statement

Traditional farming relies heavily on manual monitoring of environmental conditions. This can result in:

* Over-irrigation
* Under-irrigation
* Water wastage
* Increased labor costs
* Reduced crop yield

The goal of this project is to automate monitoring and irrigation decisions using IoT technologies.

---

## Objectives

* Monitor soil moisture levels
* Measure temperature and humidity
* Measure light intensity
* Automate irrigation control
* Generate alerts for abnormal conditions
* Log sensor data for analysis
* Display real-time data on dashboards

---

## Technologies Used

### Hardware (Simulated)

* ESP32
* DHT22 Sensor
* Soil Moisture Sensor
* LDR Sensor
* Relay Module
* Water Pump (Simulated)

### Software

* Python
* PyCharm
* Wokwi Simulator
* Git
* GitHub
* MQTT
* ThingSpeak

---

## Project Architecture

```text
Sensors
   ↓
ESP32
   ↓
Data Processing
   ↓
MQTT Communication
   ↓
Cloud Dashboard
   ↓
Alert Generation
   ↓
Pump Control
```

---

## Features

* Real-time monitoring
* Automatic irrigation control
* Soil moisture detection
* Temperature and humidity monitoring
* Light intensity monitoring
* Data logging
* Dashboard visualization
* Alert generation

---

## Folder Structure

```text
IoT-Smart-Agriculture-Monitoring-System/

├── arduino_code/
├── python_simulation/
├── dashboard/
├── data/
├── outputs/
├── images/
├── circuit_diagram/
├── docs/
├── README.md
├── requirements.txt
└── main.py
```

---

## Sensors Used

### DHT22 Sensor

Measures:

* Temperature
* Humidity

### Soil Moisture Sensor

Measures:

* Soil water content

### LDR Sensor

Measures:

* Light intensity

---

## Irrigation Logic

```text
IF Soil Moisture < Threshold
    Pump ON
ELSE
    Pump OFF
```

---

## Simulation

The project can be completely simulated using Wokwi without physical hardware.

Simulation includes:

* Sensor data generation
* Pump control
* Alert generation
* Serial monitor output
* Dashboard visualization

---

## Sample Output

```text
Temperature: 29°C
Humidity: 65%
Soil Moisture: 1200
Light Intensity: 850

Pump Status: ON

Alert: Low Soil Moisture
```

---

## How to Run

### Wokwi Simulation

1. Open Wokwi
2. Create an ESP32 project
3. Add DHT22, Soil Moisture Sensor, LDR, Relay, and LED
4. Upload the Arduino code
5. Start simulation
6. Open Serial Monitor

### Python Simulation

```bash
pip install -r requirements.txt

python main.py
```

---

## Expected Results

* Real-time sensor readings
* Automatic irrigation control
* Alert generation
* Data logging
* Dashboard updates

---

## Future Improvements

* Mobile application
* Weather API integration
* AI-based irrigation prediction
* Solar-powered deployment
* LoRa communication
* Cloud analytics

---

## Learning Outcomes

This project demonstrates:

* Internet of Things (IoT)
* Embedded Systems
* Sensor Integration
* Automation
* MQTT Communication
* Cloud Dashboards
* Data Logging
* Smart Agriculture Technologies

---

## Screenshots

Add the following screenshots:

1. Project Folder Structure
2. Wokwi Circuit Diagram
3. Sensor Readings in Serial Monitor
4. Pump ON/OFF Simulation
5. Alert Messages
6. ThingSpeak Dashboard
7. CSV Log File
8. GitHub Repository

---

## Author

Student IoT Course Project

**IoT-Enabled Smart Agriculture Monitoring System**
