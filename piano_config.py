# ─────────────────────────────────────────────────────────────
#  Breadboard Piano — Config
#  Edit this file only. No need to touch piano.py.
# ─────────────────────────────────────────────────────────────

# Button GPIO pins (one per note, left to right)
BUTTON_PINS = [0, 1, 2, 3, 4]  # C, D, E, F, G

# LED GPIO pins (must match button order above)
LED_PINS = [10, 11, 12, 13, 14]  # C, D, E, F, G

# Buzzer GPIO pin
BUZZER_PIN = 15

# Note frequencies in Hz — tweak these to tune
# C     D     E     F     G
NOTES = [262, 294, 330, 349, 392]

# Buzzer volume: 0 = silent, 65535 = max
# 32768 = 50% (recommended)
VOLUME = 32768
