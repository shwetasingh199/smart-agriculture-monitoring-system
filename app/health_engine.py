class HealthEngine:

    def calculate(
        self,
        moisture,
        temp,
        humidity
    ):

        score = 100

        if moisture < 30:
            score -= 30

        if temp > 40:
            score -= 20

        if humidity < 30:
            score -= 20

        return max(score,0)