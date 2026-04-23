from alarm.buzzer import Buzzer
from utils.logger import Logger
from utils.config import SMOKE_THRESHOLD, TEMP_THRESHOLD, GAS_THRESHOLD

logger = Logger("alarm_controller")

class AlarmController:
    def __init__(self):
        self.buzzer = Buzzer()
        self.active = False

    def evaluate(self, smoke: float, temp: float, gas: float):
        fire_detected = (
            smoke > SMOKE_THRESHOLD or
            temp > TEMP_THRESHOLD or
            gas > GAS_THRESHOLD
        )

        if fire_detected and not self.active:
            logger.warning(f"FIRE DETECTED! Smoke={smoke}, Temp={temp}, Gas={gas}")
            self.activate()
        elif not fire_detected and self.active:
            logger.info("Threat cleared. Deactivating alarm.")
            self.deactivate()

    def activate(self):
        self.active = True
        self.buzzer.on()
        logger.warning("Alarm ACTIVATED.")

    def deactivate(self):
        self.active = False
        self.buzzer.off()
        logger.info("Alarm DEACTIVATED.")
