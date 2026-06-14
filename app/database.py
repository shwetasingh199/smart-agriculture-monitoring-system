import sqlite3

from app.config import DATABASE_PATH

class DatabaseManager:

    def __init__(self):

        self.connection = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            soil_moisture INTEGER,

            temperature INTEGER,

            humidity INTEGER,

            light_intensity INTEGER,

            water_level INTEGER,

            pump_status TEXT
        )
        """)

        self.connection.commit()

    def insert_sensor_data(
        self,
        timestamp,
        soil,
        temp,
        humidity,
        light,
        water,
        pump
    ):

        self.cursor.execute("""
        INSERT INTO sensor_data(
            timestamp,
            soil_moisture,
            temperature,
            humidity,
            light_intensity,
            water_level,
            pump_status
        )
        VALUES(?,?,?,?,?,?,?)
        """,
        (
            timestamp,
            soil,
            temp,
            humidity,
            light,
            water,
            pump
        ))

        self.connection.commit()

    def fetch_data(self):

        self.cursor.execute("""
        SELECT * FROM sensor_data
        ORDER BY id DESC
        """)

        return self.cursor.fetchall()