# API Assignment

## Student Information
Name: Abdul Qayum Gawsawar


## API Used
Open-Meteo API (https://open-meteo.com/en/docs)


## Description
This project demonstrates how to use APIs in Python using the requests library.

The program makes 3 different API calls:
1. Current weather in Chicago
2. 3-day forecast in Chicago
3. Hourly temperature in New York

Each request retrieves JSON data and prints clean, readable output in the terminal.


## How to Run
1. Install dependencies:
pip install -r requirements.txt

2. Run the program:
python starter.py


## Sample Output
API Call 1: Current Weather in Chicago
============================================================
Latitude: 41.879498
Longitude: -87.64974
Timezone: America/Chicago

Current Weather:
time: 2026-04-25T23:45
interval: 900
temperature_2m: 5.8
wind_speed_10m: 10.9

============================================================
API Call 2: 3-Day Forecast in Chicago
============================================================
Latitude: 41.879498
Longitude: -87.64974
Timezone: America/Chicago

Daily Forecast:
2026-04-25 | High: 9.4°C | Low: 5.6°C
2026-04-26 | High: 11.8°C | Low: 5.7°C
2026-04-27 | High: 17.4°C | Low: 9.5°C

============================================================
API Call 3: Hourly Temperature in New York
============================================================
Latitude: 40.710335
Longitude: -73.99308
Timezone: America/New_York

Hourly Temperature - First 5 Results:
2026-04-26T00:00: 5.1°C
2026-04-26T01:00: 5.0°C
2026-04-26T02:00: 5.0°C
2026-04-26T03:00: 5.2°C
2026-04-26T04:00: 5.5°C


## Features
- Uses Open-Meteo public API
- Makes 3 API calls
- Handles errors
- Displays formatted output


## Requirements
- Python 3.x
- requests