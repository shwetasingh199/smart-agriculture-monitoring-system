import time
import sqlite3
import pandas as pd

from datetime import datetime

from app.scenario_engine import ScenarioEngine
from app.irrigation_engine import IrrigationEngine

scenario = ScenarioEngine()
irrigation = IrrigationEngine()

conn = sqlite3.connect(
    "database/agriculture.db",
    check_same_thread=False
)

while True:

    data = scenario.generate()

    pump = irrigation.evaluate(
        data["soil_moisture"]
    )

    row = {
        "Timestamp": datetime.now(),
        "Soil Moisture": data["soil_moisture"],
        "Temperature": data["temperature"],
        "Humidity": data["humidity"],
        "Water Level": data["water_level"],
        "Light": data["light_intensity"],
        "Pump": pump
    }

    try:
        old = pd.read_csv(
            "data/sensor_data.csv"
        )

        df = pd.concat(
            [old,pd.DataFrame([row])],
            ignore_index=True
        )

    except:
        df = pd.DataFrame([row])
    MAX_RECORDS = 1000

    if len(df) > MAX_RECORDS:
        df = df.tail(MAX_RECORDS)
    df.to_csv(
        "data/sensor_data.csv",
        index=False
    )

    print("New Reading Generated")

    time.sleep(5)