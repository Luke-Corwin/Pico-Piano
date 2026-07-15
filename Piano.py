from machine import Pin, PWM
import time
 
# Notes
NOTE_NAMES = ['C', 'D', 'E', 'F', 'G']
NOTE_FREQS = [262, 294, 330, 349, 392]
 
#Buttons on GP0-GP4
buttons = [Pin(p, Pin.IN, Pin.PULL_UP) for p in [0, 1, 2, 3, 4]]
 
#LEDS on GP10-GP14
leds = [Pin(p, Pin.OUT) for p in [10, 11, 12, 13, 14]]
 
#Buzzer on GP15
buzzer = PWM(Pin(15))
buzzer.duty_u16(0)  # silent at startup
 
def play(freq):
    buzzer.freq(freq)
    buzzer.duty_u16(32768)  # 50% duty = good volume
 
def stop():
    buzzer.duty_u16(0)
 
#main loop

print("Piano activated press a button to begin...")
 
while True:
    any_pressed = False
 
    for i in range(5):
        if buttons[i].value() == 0:   # LOW = pressed
            leds[i].value(1)
            play(NOTE_FREQS[i])
            print(f"{NOTE_NAMES[i]}  {NOTE_FREQS[i]} Hz")
            any_pressed = True
        else:
            leds[i].value(0)
 
    if not any_pressed:
        stop()
 
    time.sleep_ms(10)