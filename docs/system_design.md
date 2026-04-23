# System Design

## Architecture Overview

The Fire Detection Alarm System follows a sensor-controller-actuator pattern:

```
[Sensors] ──► [AlarmController] ──► [Buzzer / LED]
                    │
                [Logger]
```

## Data Flow

1. `main.py` runs a polling loop every `CHECK_INTERVAL_SECONDS`.
2. Each sensor class reads its GPIO pin and returns a float value.
3. `AlarmController.evaluate()` compares values against thresholds in `config.py`.
4. If any threshold is exceeded, the buzzer and LED are activated.
5. When all readings return to safe levels, the alarm is deactivated.
6. All events are logged with timestamps via `Logger`.

## Thresholds

| Sensor    | Safe Value | Danger Threshold |
|-----------|------------|------------------|
| Smoke     | < 60%      | ≥ 60%            |
| Temp      | < 60°C     | ≥ 60°C           |
| Gas (ppm) | < 150 ppm  | ≥ 150 ppm        |

Thresholds are configurable in `src/utils/config.py`.

## Scalability

- Add new sensors by creating a class in `src/sensors/` following the existing pattern.
- Extend `AlarmController` to support SMS/email notifications via external APIs.
- Replace simulation reads with real GPIO calls for hardware deployment.
