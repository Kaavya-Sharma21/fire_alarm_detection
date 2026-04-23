# Master — Fire Detection Alarm System

This folder contains the complete source code, hardware documentation, and tests for the Fire Detection Alarm System.

---

## Folder Structure

```
master/
├── README.md                    # This file
├── src/                         # Source code
│   ├── main.py                  # Entry point — starts the detection loop
│   ├── sensors/
│   │   ├── smoke_sensor.py      # Reads MQ-2 smoke sensor data
│   │   ├── heat_sensor.py       # Reads DHT11 temperature data
│   │   └── gas_sensor.py        # Reads MQ-135 gas sensor data
│   ├── alarm/
│   │   ├── alarm_controller.py  # Decision logic — when to trigger alarm
│   │   └── buzzer.py            # Controls buzzer GPIO output
│   └── utils/
│       ├── logger.py            # Logs events with timestamps
│       └── config.py            # Thresholds and pin configuration
├── hardware/
│   ├── circuit_diagram.md       # GPIO wiring and circuit description
│   └── components_list.md       # Bill of materials (BOM)
├── docs/
│   ├── system_design.md         # Architecture and data flow
│   └── user_manual.md           # Setup and operation guide
├── tests/
│   ├── test_smoke_sensor.py     # Unit tests for smoke sensor
│   └── test_alarm_controller.py # Unit tests for alarm logic
└── requirements.txt             # Python package dependencies
```

## How to Run

```bash
cd master
pip install -r requirements.txt
python src/main.py
```

## How to Test

```bash
cd master
python -m pytest tests/
```
