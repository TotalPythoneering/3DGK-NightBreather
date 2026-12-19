# Mission: Use the LDR module's digital D0 pin for light detection & wake-up.
# File: LightSenst3.py

from machine import Pin

# Default to GPIO 4 (must be GPIO 0-5 on ESP32-C3 to support deep sleep wake)
DEFAULT_D0_PIN = 4

def get_ldr_pin(pin_num=DEFAULT_D0_PIN):
    return Pin(pin_num, Pin.IN)

def can_see_light(pin_num=DEFAULT_D0_PIN):
    ldr_pin = get_ldr_pin(pin_num)
    # Standard LDR modules output 0 (LOW) in light, and 1 (HIGH) in darkness
    return ldr_pin.value() == 0
