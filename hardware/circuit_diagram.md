# Circuit Diagram & Wiring

## GPIO Pin Map (Raspberry Pi)

| Component       | GPIO Pin | Type   |
|-----------------|----------|--------|
| MQ-2 Smoke      | GPIO 17  | Input  |
| DHT11 Heat      | GPIO 27  | Input  |
| MQ-135 Gas      | GPIO 22  | Input  |
| Piezo Buzzer    | GPIO 18  | Output |
| LED Indicator   | GPIO 24  | Output |

## Wiring Notes

- MQ-2 and MQ-135 require 5V VCC and GND. Signal pin connects to GPIO via a voltage divider (1kΩ + 2kΩ) to step down 5V → 3.3V.
- DHT11 uses 3.3V VCC with a 10kΩ pull-up resistor on the data line.
- Buzzer connects between GPIO 18 and GND through a 100Ω current-limiting resistor.
- LED connects between GPIO 24 and GND through a 220Ω resistor.

## Schematic (ASCII)

```
3.3V ──┬── [DHT11 VCC]
       │
       └── 10kΩ ──┬── DHT11 Data ── GPIO 27
                  │
                 GND

5V ──┬── [MQ-2 VCC] ── MQ-2 Signal ── 1kΩ ──┬── GPIO 17
     │                                        │
     │                                       2kΩ
     │                                        │
    GND ─────────────────────────────────────GND

GPIO 18 ── 100Ω ── [Buzzer +] ── [Buzzer -] ── GND
GPIO 24 ── 220Ω ── [LED Anode] ── [LED Cathode] ── GND
```
