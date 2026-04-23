from utils.config import GAS_SENSOR_PIN, GAS_THRESHOLD

class GasSensor:
    def __init__(self):
        self.pin = GAS_SENSOR_PIN
        self.threshold = GAS_THRESHOLD

    def read(self) -> float:
        # Replace with actual MQ-135 ADC read in hardware deployment
        return self._simulate_read()

    def is_danger(self, value: float) -> bool:
        return value > self.threshold

    def _simulate_read(self) -> float:
        import random
        return round(random.uniform(0, 200), 2)
