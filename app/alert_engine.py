from app.config import *

class AlertEngine:

    def evaluate(self, sensor_data):

        alerts = []

        if sensor_data["soil_moisture"] < SOIL_MOISTURE_THRESHOLD:
            alerts.append("LOW SOIL MOISTURE")

        if sensor_data["temperature"] > TEMPERATURE_THRESHOLD:
            alerts.append("HIGH TEMPERATURE")

        if sensor_data["water_level"] < WATER_LEVEL_THRESHOLD:
            alerts.append("LOW WATER LEVEL")

        return alerts