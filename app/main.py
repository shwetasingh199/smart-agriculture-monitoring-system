from datetime import datetime
import pandas as pd

from app.simulator import SensorSimulator
from app.irrigation_engine import IrrigationEngine
from app.alert_engine import AlertEngine
from app.database import DatabaseManager
from app.logger import logger

simulator = SensorSimulator()

irrigation = IrrigationEngine()

alerts_engine = AlertEngine()

db = DatabaseManager()

sensor_data = simulator.generate_data()

pump_status = irrigation.evaluate(
    sensor_data["soil_moisture"]
)

alerts = alerts_engine.evaluate(
    sensor_data
)

timestamp = datetime.now()

db.insert_sensor_data(
    str(timestamp),
    sensor_data["soil_moisture"],
    sensor_data["temperature"],
    sensor_data["humidity"],
    sensor_data["light_intensity"],
    sensor_data["water_level"],
    pump_status
)

row = {
    "Timestamp": timestamp,
    "Soil Moisture": sensor_data["soil_moisture"],
    "Temperature": sensor_data["temperature"],
    "Humidity": sensor_data["humidity"],
    "Light": sensor_data["light_intensity"],
    "Water Level": sensor_data["water_level"],
    "Pump": pump_status
}

try:

    old = pd.read_csv("data/sensor_data.csv")

    new_df = pd.concat(
        [old, pd.DataFrame([row])],
        ignore_index=True
    )

except:

    new_df = pd.DataFrame([row])

new_df.to_csv(
    "data/sensor_data.csv",
    index=False
)

logger.info(f"Data Inserted: {row}")

for alert in alerts:

    logger.warning(alert)

print("Data Recorded Successfully")