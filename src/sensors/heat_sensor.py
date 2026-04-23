from utils.config import HEAT_SENSOR_PIN, TEMP_THRESHOLD

class HeatSensor:
    def __init__(self):
        self.pin = HEAT_SENSOR_PIN
        self.threshold = TEMP_THRESHOLD

    def read(self) -> float:
        # Replace with actual DHT11/DHT22 read in hardware deployment
        return self._simulate_read()

    def is_danger(self, value: float) -> bool:
        return value > self.threshold

    def _simulate_read(self) -> float:
        import random
        return round(random.uniform(20, 90), 2)
