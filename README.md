<<<<<<< HEAD
# Vermiculture IoT Monitor — Group 4E

ICS 4111 Embedded Systems and IoT semester project for George Muturi's
vermiculture beds. This package contains the ESP32 firmware and the live
web dashboard.

## Components used
- ESP32 DevKit V1
- DHT22 (air temperature + humidity)
- Capacitive soil moisture sensor
- Gravity analog pH sensor (DFRobot)

## Folder contents

```
firmware/
  boot.py   -> runs at ESP32 startup, connects to WiFi
  main.py   -> reads all 3 sensors every 10s, sends to Firebase
dashboard/
  index.html -> open in any browser, reads live data from Firebase
```

## Setup before the lab

1. Open `firmware/boot.py` and replace `YOUR_WIFI_SSID` / `YOUR_WIFI_PASSWORD`
   with the network you'll use (lab WiFi or hotspot).
2. `firmware/main.py` already points at the project's Firebase Realtime
   Database (`vermiculture-monitor-default-rtdb.firebaseio.com`). No edits
   needed unless the database URL changes.
3. Confirm `urequests` is available on the ESP32:
   ```python
   import urequests
   ```
   If it errors, connect to WiFi first then run:
   ```python
   import upip
   upip.install('micropython-urequests')
   ```

## Wiring (see wiring diagram)

| Component        | VCC  | GND | Signal | ESP32 pin |
|-------------------|------|-----|--------|-----------|
| DHT22             | 3V3  | GND | DATA   | IO4 (+10kΩ pull-up resistor VDD↔DATA) |
| Soil moisture      | 3V3  | GND | AOUT   | IO34 (analog) |
| Gravity pH sensor  | 3V3* | GND | AOUT   | IO35 (analog) |

\* Check the pH board's voltage requirement at the lab. Most Gravity pH
boards accept 3.3–5.5V. If you power it from 5V (VIN), confirm the AOUT
signal stays under 3.3V before connecting it to IO35 — add a voltage
divider if unsure, since ESP32 ADC pins are not 5V tolerant.

## pH calibration

The pH conversion in `main.py` uses placeholder constants:
```python
PH_VOLTAGE_AT_PH7 = 1.50
PH_SLOPE = -5.70
```
These must be recalibrated using pH 4.0 and pH 7.0 buffer solutions:
1. Dip the probe in pH 7.0 buffer, read `ph_voltage` from the serial output,
   set `PH_VOLTAGE_AT_PH7` to that value.
2. Dip the probe in pH 4.0 buffer, read the voltage (`v4`).
3. Compute `PH_SLOPE = (4.0 - 7.0) / (v4 - PH_VOLTAGE_AT_PH7)`.

## Running the dashboard

Just open `dashboard/index.html` in any browser (no server needed — it
fetches directly from Firebase over HTTPS). It will show "no data yet"
until the ESP32 starts publishing readings, then updates automatically
every 5 seconds.

## Firebase database structure

```
/readings/bed_01_group4e        <- latest snapshot, overwritten each cycle
/history/bed_01_group4e/<auto>  <- timestamped log for charting trends
```
=======
# vermiculture_iot_monitor_project

## Project Overview
This repository provides an overview of an IoT solution for vermiculture monitoring, key technologies used and features, and the source code used for this project.

This project was developed for **ICS 4111 - Embedded Systems and Iot** unit to monitor various conditions that contribute towards the health of vermiculture beds such as soil moisture, soil pH, humidity and temperature.

Various sensors such as the DHT22, Capacitive Soil Moisture Sensor and an Analog Soil pH sensor were collectively used to collect data in real-time, transmitted to an ESP32 microcontroller for processing, stored in a Firebase Realtime Database and visualized using a responsive web dashboard that displays current sensor reading and historical trends.

## How it works
Environmental sensors collect data from the vermiculture bed and the environment. The ESP32 microcontroller reads sensor values periodically. The sensor readings are uploaded to a Firebase Realtime Database using HTTPS request. The web dashboard periodically acquires data from the Firebase database to visualize live sensor readings, bed status indicators, historical charts and trends, and summary statistics.

## Technologies Used
## Hardware
ESP32 DevKit V1, DHT22 Temperature & Humidity Sensor, Capacitive Soil Moisture Sensor, Gravity Analog pH Sensor
## Software
MicroPython, HTML, CSS, JavaScript, Firebase Realtime Database, Rest APIs

## Key Features
**Real-time Environmental Monitoring** of environmental temperature and humidity, soil pH and soil moisture.

**Interactive Web Dashboard** displaying live sensor reading, historical charts and trends, bed status indictators

**Cloud Integration** for real-time data synchronization, historical logging of sensor data, remote accessibility through web browser and centralized data storage.

**Health Status Monitoring** for automatic classification of sensor readings, identification of beds requiring attention and bed states such as warning, healthy and alert.
>>>>>>> ae0e4f403e96fc18e571297c6224b55c5136975f
