# User Manual

## Setup

### 1. Hardware Assembly
Follow the wiring guide in `hardware/circuit_diagram.md`.

### 2. Software Installation

```bash
# Update system packages (Raspberry Pi)
sudo apt update && sudo apt upgrade -y

# Install Python 3 and pip
sudo apt install python3 python3-pip -y

# Install project dependencies
pip install -r requirements.txt
```

### 3. Configuration

Edit `src/utils/config.py` to match your GPIO wiring and adjust detection thresholds:

```python
SMOKE_SENSOR_PIN = 17    # Change to your actual pin
SMOKE_THRESHOLD  = 60.0  # Adjust sensitivity
```

### 4. Running the System

```bash
cd master
python src/main.py
```

To run as a background service:

```bash
nohup python src/main.py &
```

## Alarm Behavior

| Event              | Response                        |
|--------------------|---------------------------------|
| Fire detected      | Buzzer ON, LED ON, log WARNING  |
| Threat cleared     | Buzzer OFF, LED OFF, log INFO   |
| System start       | Log INFO                        |
| Manual stop (Ctrl+C) | Graceful shutdown             |

## Troubleshooting

- **No sensor readings**: Check GPIO pin numbers in `config.py` match physical wiring.
- **False alarms**: Increase threshold values in `config.py`.
- **Buzzer not sounding**: Verify the buzzer is wired correctly (polarity matters on some models).
