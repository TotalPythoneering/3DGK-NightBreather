import time
import machine
import esp32
from LightSenst3 import can_see_light, get_ldr_pin
from Fader2 import fade, go_dark

wake_func = None

DEBUG = False          # Set to True to prevent deep sleep during testing
LDR_PIN_NUM = 4        # Must be GPIO 0-5 on ESP32-C3

HOUR = 60 * 60
ZSLEEP_MS = int(round(0.1 * HOUR * 1000))   # Milliseconds to SLEEP (6 mins)
ZBLINK_SEC = int(round(0.5 * HOUR))         # Seconds to BLINK (30 mins)

light_counter = 0
dark_start_time = None

go_dark()

def go_to_sleep(wake_on_dark=True):
    go_dark()
    if DEBUG:
        print("DEBUG: Skipping deepsleep.")
        time.sleep(2)
        return

    if wake_func and wake_on_dark:
        # Configure D0 pin to wake the ESP32-C3 when it goes HIGH (1 = Dark)
        ldr_pin = get_ldr_pin(LDR_PIN_NUM)
        wake_func(pins=(ldr_pin,), level=esp32.WAKEUP_ANY_HIGH)
        machine.deepsleep()
    else:
        # Timed sleep if it stayed dark past ZBLINK_SEC
        machine.deepsleep(ZSLEEP_MS)

# See if the wakeup feature is supported
for waker in ('wake_on_ext1', 'wake_on_gpio', 'wake_on_ext0'):
    if hasattr(esp32, waker):
        wake_func = getattr(esp32, waker)
        break

if DEBUG:
    import sys
    print(*sys.implementation, sep='\n')
    if not wake_func:
        print('WARNING: Hardware wake-up not available.')
    else:
        print('SUCCESS: Wake-up support is available.')

while True:
    if not can_see_light(LDR_PIN_NUM):
        # It is DARK (D0 == 1)
        if dark_start_time is None:
            dark_start_time = time.time()
        elif (time.time() - dark_start_time) > ZBLINK_SEC:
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
