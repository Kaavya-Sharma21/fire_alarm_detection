from utils.config import SMOKE_SENSOR_PIN, SMOKE_THRESHOLD

class SmokeSensor:
    def __init__(self):
        self.pin = SMOKE_SENSOR_PIN
        self.threshold = SMOKE_THRESHOLD

    def read(self) -> float:
        # Replace with actual GPIO/ADC read in hardware deployment
        # e.g., return GPIO.input(self.pin)
        return self._simulate_read()

    def is_danger(self, value: float) -> bool:
        return value > self.threshold

    def _simulate_read(self) -> float:
        import random
        return round(random.uniform(0, 100), 2)
