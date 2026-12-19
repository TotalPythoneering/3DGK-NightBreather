# File: Fader2.py
import machine
import time

# Set the GPIO pin connected to the LED
led_pin_number = 3
led = machine.PWM(machine.Pin(led_pin_number), freq=1000)

def go_dark():
    # pull the LED ping low to stop the light.
    led.duty(0)
    

# Function to fade the LED
def fade():
    # Fade in (increase brightness)
    for duty in range(0, 1024, 5): # Adjust step for speed
        led.duty(duty)
        time.sleep_ms(2) # Adjust delay for speed

    # Fade out (decrease brightness)
    for duty in range(1023, -1, -5): # Adjust step for speed
        led.duty(duty)
        time.sleep_ms(12) # Adjust delay for speed
    go_dark()


# Main loop to make the LED breathe continuously
def mainloop():
    go_dark()
    while True:
        fade()

if __name__ == '__main__':
    mainloop()
