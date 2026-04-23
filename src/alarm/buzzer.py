from utils.config import BUZZER_PIN

class Buzzer:
    def __init__(self):
        self.pin = BUZZER_PIN
        self._state = False

    def on(self):
        self._state = True
        # Replace with GPIO.output(self.pin, GPIO.HIGH) on real hardware
        print(f"[BUZZER] ON — GPIO pin {self.pin}")

    def off(self):
        self._state = False
        # Replace with GPIO.output(self.pin, GPIO.LOW) on real hardware
        print(f"[BUZZER] OFF — GPIO pin {self.pin}")

    @property
    def is_active(self) -> bool:
        return self._state
