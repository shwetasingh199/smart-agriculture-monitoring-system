from app.config import SOIL_MOISTURE_THRESHOLD

class IrrigationEngine:

    def evaluate(self, moisture):

        if moisture < SOIL_MOISTURE_THRESHOLD:
            return "ON"

        return "OFF"