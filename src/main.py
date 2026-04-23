import time
from sensors.smoke_sensor import SmokeSensor
from sensors.heat_sensor import HeatSensor
from sensors.gas_sensor import GasSensor
from alarm.alarm_controller import AlarmController
from utils.logger import Logger
from utils.config import CHECK_INTERVAL_SECONDS

logger = Logger("main")

def main():
    logger.info("Fire Detection Alarm System starting...")

    smoke = SmokeSensor()
    heat = HeatSensor()
    gas = GasSensor()
    alarm = AlarmController()

    try:
        while True:
            smoke_level = smoke.read()
            temperature = heat.read()
            gas_level = gas.read()

            logger.info(f"Smoke={smoke_level} | Temp={temperature}°C | Gas={gas_level}")

            alarm.evaluate(smoke_level, temperature, gas_level)

            time.sleep(CHECK_INTERVAL_SECONDS)

    except KeyboardInterrupt:
        logger.info("System stopped by user.")
        alarm.deactivate()

if __name__ == "__main__":
    main()
