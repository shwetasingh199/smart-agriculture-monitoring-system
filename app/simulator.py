import random

class SensorSimulator:

    def generate(self, season):

        if season == "Summer":

            return {
                "soil_moisture": random.randint(10,40),
                "temperature": random.randint(35,45),
                "humidity": random.randint(20,50),
                "light": random.randint(700,1000),
                "water_level": random.randint(30,100)
            }

        elif season == "Rainy":

            return {
                "soil_moisture": random.randint(60,100),
                "temperature": random.randint(20,30),
                "humidity": random.randint(70,100),
                "light": random.randint(200,500),
                "water_level": random.randint(60,100)
            }

        elif season == "Winter":

            return {
                "soil_moisture": random.randint(40,80),
                "temperature": random.randint(10,25),
                "humidity": random.randint(40,80),
                "light": random.randint(300,700),
                "water_level": random.randint(50,100)
            }

        else:

            return {
                "soil_moisture": random.randint(5,25),
                "temperature": random.randint(40,50),
                "humidity": random.randint(10,30),
                "light": random.randint(800,1000),
                "water_level": random.randint(10,40)
            }