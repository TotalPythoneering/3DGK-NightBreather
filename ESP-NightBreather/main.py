# File: main_fader.py
# Mission: Run the fader only when dark.
# Note: We're using the LDR MODULE - not the 10K twisty bug.

import time
from LightSenst2 import can_see_light
from Fader1 import fade

while True:
    if not can_see_light():
        fade()
    else:
        time.sleep(1)
