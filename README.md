# Breadboard Piano — Raspberry Pi Pico

A 5-key playable piano on a breadboard. Each button plays a musical note through a passive buzzer and lights up its corresponding LED. Plays C D E F G.

## Parts
- Raspberry Pi Pico
- 5 push buttons
- 5 LEDs (any color)
- 5x 220Ω resistors (one per LED)
- Passive buzzer
- Jumper wires + breadboard

## Wiring

### Buttons (GP0–GP4)
Each button: one leg to GPIO pin, other leg to GND rail. No resistors needed — code uses built-in pull-ups.

| Note | Button GPIO | LED GPIO |
|------|------------|----------|
| C | GP0 | GP10 |
| D | GP1 | GP11 |
| E | GP2 | GP12 |
| F | GP3 | GP13 |
| G | GP4 | GP14 |

### LEDs
Each LED: long leg (anode) → 220Ω resistor → GPIO pin. Short leg (cathode) → GND rail.

### Buzzer
- Buzzer + → GP15
- Buzzer − → GND rail

## Running
1. Copy `piano_config.py` and `piano.py` onto the Pico
2. Run `piano.py` in Thonny
3. Press any button — LED lights up and note plays

## Config
Edit `piano_config.py` to change pins, note frequencies, or buzzer volume without touching the main code.

## Notes
- Must use a passive buzzer — active buzzers can only make one fixed tone
- GP15 is a PWM pin which is required for variable pitch audio
- Pico left-side pin row 19 is GND — skip it when wiring LED 5 (GP14 is row 20)
