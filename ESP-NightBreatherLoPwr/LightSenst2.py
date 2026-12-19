# Mission: Use that simple light on/of detection MODULE.
# File: LightSenst2.py

from machine import Pin, ADC
import time

def can_see_light(pin=4):
    ldr_pin = Pin(pin) 
    adc = ADC(ldr_pin)
    # Configure ADC attenuation (optional, for voltage range adjustment)
    # ADC.ATTN_0DB: 0-1V, ADC.ATTN_2_5DB: 0-1.5V, ADC.ATTN_6DB: 0-2V, ADC.ATTN_11DB: 0-3.6V
    adc.atten(ADC.ATTN_11DB) 
    # Read the analog value (0-4095 by default)
    light_value = adc.read()
    return (light_value < 4000)

