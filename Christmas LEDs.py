from machine import Pin
import time

red_led = Pin(15, Pin.OUT)
green_led = Pin(14, Pin.OUT)

try:
    while True:
        # Red flash
        red_led.value(1)
        green_led.value(0)
        time.sleep(0.5)

        # Green flash
        red_led.value(0)
        green_led.value(1)
        time.sleep(0.5)
except KeyboardInterrupt:
    # Turn both LEDs off when you stop the script
    red_led.value(0)
    green_led.value(0)