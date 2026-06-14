import random

class ScenarioEngine:

    def __init__(self):
        self.scenario = "Normal"

    def set_scenario(self, scenario):
        self.scenario = scenario

    def generate(self):

        if self.scenario == "Drought":

            return {
                "soil_moisture": random.randint(5,25),
                "temperature": random.randint(35,45),
                "humidity": random.randint(20,40),
                "light_intensity": random.randint(800,1000),
                "water_level": random.randint(15,40)
            }

        elif self.scenario == "Rainy":

            return {
                "soil_moisture": random.randint(70,100),
                "temperature": random.randint(20,30),
                "humidity": random.randint(70,95),
                "light_intensity": random.randint(200,500),
                "water_level": random.randint(70,100)
            }

        elif self.scenario == "Heat Wave":

            return {
                "soil_moisture": random.randint(10,35),
                "temperature": random.randint(40,50),
                "humidity": random.randint(20,35),
                "light_intensity": random.randint(900,1200),
                "water_level": random.randint(20,60)
            }

        else:

            return {
                "soil_moisture": random.randint(40,70),
                "temperature": random.randint(25,35),
                "humidity": random.randint(40,70),
                "light_intensity": random.randint(400,700),
                "water_level": random.randint(50,90)
            }