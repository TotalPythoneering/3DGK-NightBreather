# File: main_fader2.py
''' Mission: Run the fader only when dark.
(1) Deep sleep (save ~99% of power!) when sure it's light.
(2) Only blink for a short while - again saving power.
Note: We're using the LDR MODULE - not the 10K twisty bug.
'''

import time, machine
from LightSenst2 import can_see_light
from Fader2 import fade, go_dark

DEBUG = True
HOURS_SLEEP = 0.1
HOURS_BLINK = 0.5

HOUR = 60 * 60 # seconds in an hour
ZSLEEP = int(round(float(HOURS_SLEEP * HOUR) * 1000))
times = 0
sec_faded = 0
go_dark()

def deepsleep():
    go_dark()
    if not DEBUG:
        machine.deepsleep(ZSLEEP) # ms of the hours  

while True:
    if not can_see_light():
        pw_time = time.time()
        if not sec_faded:
            sec_faded = pw_time
        elif pw_time - sec_faded > HOURS_BLINK * HOUR:
            deepsleep()          
        times = 0
        fade()
    else:
        sec_faded = 0
        time.sleep(1)
        times += 1
        if times > 60:
            deepsleep()
