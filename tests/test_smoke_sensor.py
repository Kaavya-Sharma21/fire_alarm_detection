import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from sensors.smoke_sensor import SmokeSensor

def test_read_returns_float():
    sensor = SmokeSensor()
    value = sensor.read()
    assert isinstance(value, float)

def test_is_danger_above_threshold():
    sensor = SmokeSensor()
    assert sensor.is_danger(sensor.threshold + 1) is True

def test_is_safe_below_threshold():
    sensor = SmokeSensor()
    assert sensor.is_danger(sensor.threshold - 1) is False
