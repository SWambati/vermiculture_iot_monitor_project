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
