import pandas as pd
import sqlite3

DATABASE_PATH = "database/agriculture.db"

class DataService:

    def load_csv(self):

        try:
            return pd.read_csv("data/sensor_data.csv")
        except:
            return pd.DataFrame()

    def load_database(self):

        conn = sqlite3.connect(DATABASE_PATH)

        df = pd.read_sql_query(
            "SELECT * FROM sensor_data",
            conn
        )

        conn.close()

        return df

    def latest_record(self):

        df = self.load_csv()

        if len(df) == 0:
            return None

        return df.iloc[-1]