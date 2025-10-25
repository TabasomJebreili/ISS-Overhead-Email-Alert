import requests
from datetime import datetime
import smtplib
import time
import os
from dotenv import load_dotenv

load_dotenv()

MY_LAT = float(os.getenv("MY_LAT"))
MY_LONG = float(os.getenv("MY_LONG"))
MY_MAIL = os.getenv("MY_MAIL")
MY_PASS = os.getenv("MY_PASS")
TO_MAIL = os.getenv("TO_MAIL")


def is_iss_close():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])
    if ((MY_LAT - 5) <= iss_latitude <= (MY_LAT + 5)) and ((MY_LONG - 5) <= iss_longitude <= (MY_LONG + 5)):
        return True


def is_sky_dark():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now().hour
    if time_now >= sunset or time_now <= sunrise:
        return True


while True:
    time.sleep(60)
    if is_sky_dark() and is_iss_close():
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=MY_MAIL, password=MY_PASS)
            connection.sendmail(from_addr=MY_MAIL, to_addrs=TO_MAIL,
                                msg="Subject:Look up!\n\nThe ISS is in your sky!")
