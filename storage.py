import csv
import os
from datetime import datetime


def save_reading(meter_id, reading):

    os.makedirs("data", exist_ok=True)

    file_exists = os.path.exists("data/water_readings.csv")

    with open("data/water_readings.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Meter ID", "Reading", "Date and Time"])

        writer.writerow([
            meter_id,
            reading,
            datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        ])