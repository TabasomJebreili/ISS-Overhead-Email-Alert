# ISS Notifier Bot

A simple Python script that sends you an email when the International Space Station is
passing over your location at night.

## Features
- Checks ISS position and your location via public APIs
- Sends an email alert when the ISS is overhead and the sky is dark
- All settings (location, email, password) are stored in environment variables

## Usage
1. Add your details to a `.env` file:
MY_LAT=...
MY_LONG=...
MY_MAIL=...
MY_PASS=...
TO_MAIL=...
2. Install requirements: `pip install -r requirements.txt`
3. Run: `python main.py`

## Requirements
- requests
- python-dotenv


*Created by Tabasom*

