class Analytics:

    def calculate_statistics(self, df):

        return {
            "avg_soil": round(df["Soil Moisture"].mean(), 2),
            "avg_temp": round(df["Temperature"].mean(), 2),
            "avg_humidity": round(df["Humidity"].mean(), 2),
            "avg_water": round(df["Water Level"].mean(), 2)
        }

    def total_pump_on(self, df):

        return len(
            df[df["Pump"] == "ON"]
        )

    def moisture_health(self, value):

        if value < 30:
            return "Critical"

        elif value < 50:
            return "Warning"

        return "Healthy"