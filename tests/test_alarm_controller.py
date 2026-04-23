import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from alarm.alarm_controller import AlarmController
from utils.config import SMOKE_THRESHOLD, TEMP_THRESHOLD, GAS_THRESHOLD

def test_alarm_activates_on_high_smoke():
    alarm = AlarmController()
    alarm.evaluate(SMOKE_THRESHOLD + 10, 25.0, 50.0)
    assert alarm.active is True

def test_alarm_activates_on_high_temp():
    alarm = AlarmController()
    alarm.evaluate(10.0, TEMP_THRESHOLD + 10, 50.0)
    assert alarm.active is True

def test_alarm_deactivates_when_safe():
    alarm = AlarmController()
    alarm.evaluate(SMOKE_THRESHOLD + 10, 25.0, 50.0)
    assert alarm.active is True
    alarm.evaluate(10.0, 25.0, 50.0)
    assert alarm.active is False
