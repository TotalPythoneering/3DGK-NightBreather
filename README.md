# 🤖3D Geekery (3DGK): Ye Olde Night Breathers

Sharing a fun 'lille ditty we cobbled together in stages. First with a twist (dead bug,) next 'polling' a module to mange power (common LDR,) then with a 'wake on light' feature for a tad more power savings.

The grail, of course, would be to do [a little custom-hardware hacking](https://github.com/TotalPythoneering/3DGK-NightBreather#notes).

## Hardware Requirements

* **Microcontroller:** ESP32-C board (e.g., ESP32-C3 SuperMini, ESP32-C6 DevKit) running MicroPython
* **Light Sensor:** Common 3-pin or 4-pin photoresistor (LDR) module
* **LED:** Standard 3mm or 5mm LED
* **Resistor:** 220Ω – 330Ω current-limiting resistor for the LED
* **Wiring:** Jumper wires / breadboard

![LDR Module](./_images/COTS_LDR_Module.png)

## Value-Adds

[Circuit](https://youtu.be/LrGBiATdNQg), [Code](https://github.com/TotalPythoneering/3DGK-NightBreather/blob/main/ESP-NightBreatherLoPwr/LightSenst2.py), &amp; [3D Prints](https://www.thingiverse.com/make:1272514).

You can [learn MicroPython here](https://www.manning.com/livevideo/python-1000-micropython-for-everyone).

--- We're also on [Rumble.com](https://rumble.com/shorts/v7k6k2m) ... of course! 👀

![Crumb Testing](./_images/Build01.png)


# 🤖ESP-NightBreather1

The one to use when you've created a "dead bug" circuit. Mine was a common photo-resistor + 10K limiter. Note that not all photoresistors are the same - even the common ones segregate around 3 resistive values:

## COTS Photoresistor Resistance Reference

For commercial off-the-shelf (COTS) cadmium sulfide (CdS) photoresistors, the observed resistance at a standardized light intensity of **10 lux** typically ranges from **2 kΩ to 200 kΩ**, depending on the specific part number, and varies by **±30% to ±50%** between individual units of the exact same model.

Because COTS photoresistors have wide manufacturing tolerances and no standardized naming across all vendors, manufacturers bin them by their resistance range under a standard 10 lux test light (typically a 2856 K tungsten source after pre-conditioning).

### Standard Models at 10 Lux

The most common photoresistors belong to the **GL55xx** (5 mm) series. Even under identical 10 lux lighting, two resistors from the same batch can sit at opposite ends of their rated min/max window:

| Model Series | Light Resistance (at 10 Lux) | Dark Resistance (0 Lux, Min) | Gamma (γ 100/10) |
| :--- | :--- | :--- | :--- |
| **GL5506 / PGM5506** | 2 kΩ – 6 kΩ | 0.15 MΩ | 0.6 |
| **GL5516** | 5 kΩ – 10 kΩ | 0.5 MΩ | 0.5 |
| **GL5528** | 10 kΩ – 20 kΩ | 1.0 MΩ | 0.6 |
| **GL5537-1** | 20 kΩ – 30 kΩ | 2.0 MΩ | 0.6 |
| **GL5537-2** | 30 kΩ – 50 kΩ | 3.0 MΩ | 0.7 |
| **GL5539** | 50 kΩ – 100 kΩ | 5.0 MΩ | 0.8 |
| **GL5549** | 100 kΩ – 200 kΩ | 10.0 MΩ | 0.9 |
| **VT90N2** | 12 kΩ – 36 kΩ (24 kΩ typ.) | 0.5 MΩ | — |
| **PDV-P9006** | 80 kΩ – 200 kΩ | 5.0 MΩ | — |


# 🤖ESP-NightBreather2

Using just about any common 3 or 4 wire LDR Module. Sleep / poll sensor edition.

A low-power MicroPython project for the **ESP32-C** series (such as ESP32-C3 or ESP32-C6) that creates a breathing LED nightlight. It uses a photoresistor (LDR) module to detect ambient light, fades an LED only when dark, and enters deep sleep during daytime or after a set runtime to save battery power.


# 🤖ESP-NightBreather3

This project dual manages that LDR's pin for "wake-on darkness" 'Ops. Once again using just about any common 3 / 4 wire LDR Module this folder re-uses that LDR's pin to now WAKE the microprocessor, as well.

# 💥Caveats

* **Different sleep on classic ESP32s:** On chips like the original ESP32, S2, and S3, calling ```wake_on_gpio()``` will configure a pin to wake from ```machine.lightsleep()```, not ```machine.deepsleep()```. Those chips require EXT0 or EXT1 hardware to wake from deep sleep.

* **Firmware versions matter:** That ```wake_on_gpio()``` was added to MicroPython relatively recently ([around v1.21–v1.23](https://github.com/TotalPythoneering/3DGK-NightBreather/blob/54aaa461fb98c78705e5a9c5d4f7b9820de0eb7e/ESP-NightBreather3/main.py#L49)) to support RISC-V chips like the C3 and to expose light-sleep GPIO wake-ups on Xtensa chips. Older firmware builds won't have it at all.

* **Cross-chip pattern:** If you are writing code meant to run across different ESP32 variants, check for the attribute dynamically with ```hasattr(esp32, "wake_on_ext1")``` vs. ```hasattr(esp32, "wake_on_gpio")```.

---

# 🤖Wiring Diagram

```text
  Photoresistor Module                ESP32-C (C3 / C6)
 ┌────────────────────┐              ┌─────────────────┐
 │                    │              │                 │
 │   VCC (+) ─────────┼──────────────┼──► 3V3 (3.3V)   │
 │   GND (-) ─────────┼──────────────┼──► GND          │
 │   AO / S  ─────────┼──────────────┼──► GPIO 4       │
 │   DO (Unused)      │              │                 │
 └────────────────────┘              │                 │
                                     │    GPIO 3 ──────┼──► [220Ω - 330Ω] ──► LED (+)
                                     │    GND ─────────┼────────────────────► LED (-)
                                     └─────────────────┘
```

## Pin Connections

| Component Pin | ESP32-C Pin | Code Reference & Function |
| :--- | :--- | :--- |
| **LDR Module `VCC` (`+`)** | **3V3** | Powers the module safely at 3.3V logic levels. |
| **LDR Module `GND` (`-`)** | **GND** | Common ground. |
| **LDR Module `AO` (`S`)** | **GPIO 4** | Analog light reading (`ADC(Pin(4))` in `LightSenst2.py`). |
| **LDR Module `DO`** | *Disconnected* | Unused (code reads analog voltage rather than digital threshold). |
| **LED Anode (`+`, longer leg)** | **GPIO 3** *(via resistor)* | PWM breathing output (`led_pin_number = 3` in `Fader2.py`). |
| **LED Cathode (`-`, shorter leg)** | **GND** | Common ground. |

> **Important:** Always connect the sensor's `VCC` to **3V3**, not `5V`. ESP32-C GPIO pins are not 5V-tolerant and can be damaged by higher input voltages.

# 🤖Project Structure

* **`main.py`:** Main control loop handling light detection, active blink duration limits, and deep-sleep power management.
* **`LightSenst2.py`:** Configures `GPIO 4` with `ADC.ATTN_11DB` (0–3.6V range) and returns `True` when ambient light is detected (`light_value < 4000`).
* **`Fader2.py`:** Controls the PWM breathing effect on `GPIO 3` at 1000 Hz.
* **`boot.py`:** Standard MicroPython boot initialization script.

## Configuration

Adjust the behavior at the top of `main.py`:

```python
DEBUG = True        # Set to False to enable actual hardware deep sleep
HOURS_SLEEP = 0.1   # Duration (in hours) to stay in deep sleep
HOURS_BLINK = 0.5   # Maximum continuous runtime (in hours) before sleeping
```

### Adjusting Light Sensitivity
Most LDR modules output a lower voltage in bright light and a higher voltage (approaching `4095`) in the dark. 
* If the LED stays on in bright light, lower the threshold in `LightSenst2.py` (e.g., `light_value < 3000`).
* If your specific module outputs *high* voltage in bright light, invert the comparison to `light_value > 1000`.

## Deployment
1. Flash MicroPython onto your ESP32-C board.
2. Upload `boot.py`, `Fader2.py`, `LightSenst2.py`, and `main.py` to the root directory of the board (using Thonny, `mpremote`, or `ampy`).
3. Set `DEBUG = False` in `main.py` once testing is complete so `machine.deepsleep()` engages automatically.

## Power & Battery Life Notes

* **Deep Sleep Current:** An ESP32-C3 or ESP32-C6 typically draws **~15 µA – 45 µA** in deep sleep (depending on the onboard voltage regulator and USB-to-serial chip).
* **Sensor Standby Draw:** Because the LDR module's `VCC` is wired directly to `3V3`, its onboard voltage divider continuously draws roughly **0.1 mA – 0.3 mA** even during deep sleep.
* **Estimated Runtime:** On a standard **1000 mAh LiPo battery**, expect roughly **2 to 4 weeks** of standby/nighttime operation with continuous sensor power, or **several months** if you rewire the module's `VCC` to a spare GPIO pin and power it down before calling `machine.deepsleep()`.

# 🤖Troubleshooting

* **Board doesn't wake up or throws a `TypeError` on sleep:** Ensure `machine.deepsleep()` receives an integer rather than a float (e.g., `machine.deepsleep(int(HOURS_SLEEP * HOUR * 1000))`).
* **LED never turns on in the dark:** Verify that `GPIO 4` is connected to the module's **`AO` (Analog Out)** pin rather than `DO`, and check that the LED's longer leg (`+`) goes to `GPIO 3`.
* **Cannot interrupt code in Thonny/REPL:** When `DEBUG = False`, the board immediately enters deep sleep and drops its USB serial connection. Set `DEBUG = True` while developing, or hold the board's **BOOT** button while pressing **RESET** to force bootloader mode.

# 🤖NOTES
Using the LDR module's Digital Output (DO) pin lets the ESP32-C3 stay in deep sleep indefinitely during daylight and wake up the exact instant it gets dark—without needing ADC polling or waking up every 6 minutes just to check the light.

### Important ESP32-C3 Hardware Note for DO Deep-Sleep Wake

• Use an RTC-capable GPIO (GPIO 0 through GPIO 5): On the ESP32-C3, only GPIO 0–5 can wake the chip from deep sleep (```esp32.wake_on_ext0``` / ```esp32.wake_on_ext1``` / ```esp32.wake_on_gpio```). GPIO 4 works great.

• Keep VCC on 3.3V (no GPIO power switching): Because the LM393 comparator on the LDR module must stay powered during sleep to watch for darkness and trigger DO, wire the module's VCC directly to 3.3V (LDR_POWER_PIN = None). (Tip: If you want extra battery savings, desoldering or covering the module's power LED cuts its idle draw by ~80%.)

• DO Polarity: Standard 4-pin LDR modules output LOW (0) when light is above the potentiometer threshold and HIGH (1) when it gets dark so waking on ```esp32.WAKEUP_ANY_HIGH``` triggers immediately at dusk.


