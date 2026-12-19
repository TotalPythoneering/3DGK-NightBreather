# File: main.py
# STATUS: Good to go, yet read the 'Caveats Section' in README.md

''' Mission: Run the fader only when dark.
(1) Deep sleep indefinitely when light, waking immediately via D0 when dark.
(2) Only blink for a set duration (HOURS_BLINK) to save battery, then sleep.
'''

import time
import machine
import esp32
from LightSenst3 import can_see_light, get_ldr_pin
from Fader2 import fade, go_dark

DEBUG = False          # Set to True to prevent deep sleep during testing
LDR_PIN_NUM = 4        # Must be GPIO 0-5 on ESP32-C3

HOUR = 60 * 60
ZSLEEP_MS = int(round(0.1 * HOUR * 1000))   # Miliseconds to SLEEP
ZBLINK_MS = int(round(0.5 * HOUR * 1000))   # Miliseconds to BLINK

light_counter = 0
dark_start_time = None

go_dark()

def go_to_sleep(wake_on_dark=True):
    go_dark()
    if DEBUG:
        print("DEBUG: Skipping deepsleep.")
        time.sleep(2)
        return

    if wake_on_dark:
        # Configure D0 pin to wake the ESP32-C3 when it goes HIGH (1 = Dark)
        ldr_pin = get_ldr_pin(LDR_PIN_NUM)
        # SEE 'Caveats' Section in README.md
        # esp32.wake_on_ext1(pins=(ldr_pin,), level=esp32.WAKEUP_ANY_HIGH)
        esp32.wake_on_gpio(pins=(ldr_pin,), level=esp32.WAKEUP_ANY_HIGH)
        # Sleep indefinitely until D0 detects darkness
        machine.deepsleep()
    else:
        # Timed sleep if it stayed dark past HOURS_BLINK
        machine.deepsleep(ZSLEEP_MS)

if DEBUG:
    # SEE 'Caveats' Section in README.md
    import sys
    print(*sys.implementation, sep='\n')

while True:
    if not can_see_light(LDR_PIN_NUM):
        # It is DARK (D0 == 1)
        if dark_start_time is None:
            dark_start_time = time.time()
        elif (time.time() - dark_start_time) > ZBLINK_MS:
            # Exceeded max blink time; sleep for ZSLEEP_MS without D0 wake
            go_to_sleep(wake_on_dark=False)
            
        light_counter = 0
        fade()
    else:
        # It is LIGHT (D0 == 0)
        dark_start_time = None
        time.sleep(1)
        light_counter += 1
        if light_counter > 60:
            # Confirmed daylight for 60s; sleep until D0 goes HIGH again
            go_to_sleep(wake_on_dark=True)
