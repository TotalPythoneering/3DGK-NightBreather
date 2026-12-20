# 🤖3D Geekery (3DGK): Night Breathers

Sharing a fun 'lille ditty we cobbled together in stages. First with a twist (dead bug,) next 'polling' a module to mange power (common LDR,) then with a 'wake on night' feature for a tad more power savings.

## Findings
✅ The resistance of common photoresistors vary - even in the same bag. We'll need add-on resistors to tune detection thresholds.

✅ The above resistance varies so much that the potentiometer add-on of an LDR Module makes sense for on-board and in-field tuning.

✅ Note that LDR Modules offer either AO (analog out,) DO (digital out,) or both. 

✅ MicroPython's "pin wake" feature is awesome, yet [unevenly supported](https://github.com/TotalPythoneering/3DGK-NightBreather/blob/dd98821fb05fba3fd43dcce6c02aed871484c5d9/ESP-NightBreather3/main.py#L37).

## Hardware Requirements

* **Microcontroller:** ESP32-C board (e.g., ESP32-C3 SuperMini, ESP32-C6 DevKit) running MicroPython
* **Light Sensor:** Either a custom photoresistor + resistor leveler, or a common 3-pin or 4-pin LDR Module
* **LED:** Standard 3mm or 5mm LED
* **Resistor:** 220Ω – 330Ω current-limiting resistor for the LED
* **Wiring:** Jumper wires / breadboard

![LDR Module](./_images/COTS_LDR_Module.png)

> **Important:** Always connect the sensor's `VCC` to **3V3**, not `5V`. ESP32-C GPIO pins are not 5V-tolerant and can be damaged by higher input voltages.

## Value-Adds

* [Video](https://youtu.be/LrGBiATdNQg)

* [Code](https://github.com/TotalPythoneering/3DGK-NightBreather/blob/main/ESP-NightBreatherLoPwr/LightSenst2.py)

* [3D Prints](https://www.thingiverse.com/make:1272514)

* You can [learn MicroPython here](https://www.manning.com/livevideo/python-1000-micropython-for-everyone)

* We're also on [Rumble.com](https://rumble.com/shorts/v7k6k2m) ... of course! 👀

![Crumb Testing](./_images/Build01.png)


# 🤖ESP-NightBreather1

The code base in this folder is one to use when we've created a "dead bug" circuit. Mine was a common photo-resistor + 10K limiter. 

```text
  Dead Bug                           ESP32-C (C3 / C6)
 ┌────────────────────┐              ┌─────────────────┐
 │                    │              │                 │
 │   VCC (+) ─────────┼──────────────┼──  3V3 (3.3V)   │
 │   GND (-) ─────────┼──────────────┼──► GPIO 4       │
 │                    │              │                 │
 │                    │              │                 │
 └────────────────────┘              │                 │
                                     │    GPIO 3 ──────┼──► [220Ω - 330Ω] ──► LED (+)
                                     │    GND ─────────┼────────────────────► LED (-)
                                     └─────────────────┘
```

Note that not all photoresistors are the same - even the common ones segregate around 3 resistive values.

## 💥Caveats

* The most common photoresistors belong to the **GL55xx** (5 mm) series. 

* Even under identical 10 lux lighting, two resistors from the same batch can sit at opposite ends of their rated min/max window:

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

The next project can use just about any common 3 or 4 wire LDR Module. 

```text
  Photoresistor                       ESP32-C (C3 / C6)
 ┌────────────────────┐              ┌─────────────────┐
 │                    │              │                 │
 │   VCC (+) ─────────┼──────────────┼──  3V3 (3.3V)   │
 │   GND (-) ─────────┼──────────────┼──► GND          │
 │   AO      ─────────┼──────────────┼──► GPIO 4       │
 │   DO  (Unused)     │              │                 │
 └────────────────────┘              │                 │
                                     │    GPIO 3 ──────┼──► [220Ω - 330Ω] ──► LED (+)
                                     │    GND ─────────┼────────────────────► LED (-)
                                     └─────────────────┘
```

The approach is to sleep, then poll our LDR Module.


## Adjusting Light Sensitivity [AO]
Most LDR Modules output a lower voltage in bright light and a higher voltage (approaching `4095`) in the dark. 
* If the LED stays on in bright light, lower the threshold in `LightSenst2.py` (e.g., `light_value < 3000`).
* If your specific module outputs *high* voltage in bright light, invert the comparison to `light_value > 1000`.

## 💥Caveats

* Be sure to select the proper pin on the LDR Module - We used DO.

# 🤖ESP-NightBreather3

* This project dual manages that LDR's pin for "wake-on darkness" 'feature. 

```text
  Photoresistor Module                ESP32-C (C3 / C6)
 ┌────────────────────┐              ┌─────────────────┐
 │                    │              │                 │
 │   VCC (+) ─────────┼──────────────┼──  3V3 (3.3V)   │
 │   GND (-) ─────────┼──────────────┼──► GND          │
 │   AO  (Unused)     |              |                 │
 │   DO      ─────────┼──────────────┼──► GPIO 4       │
 └────────────────────┘              │                 │
                                     │    GPIO 3 ──────┼──► [220Ω - 330Ω] ──► LED (+)
                                     │    GND ─────────┼────────────────────► LED (-)
                                     └─────────────────┘
```

* The code in the folder also re-uses that LDR's pin to now WAKE the microprocessor, if supported, as well.

## 💥Caveats

* **Different sleep on classic ESP32s:** On chips like the original ESP32, S2, and S3, calling ```wake_on_gpio()``` will configure a pin to wake from ```machine.lightsleep()```, not ```machine.deepsleep()```. Those chips require EXT0 or EXT1 hardware to wake from deep sleep.

* **Firmware versions matter:** That ```wake_on_gpio()``` was added to MicroPython relatively recently ([around v1.21–v1.23](https://github.com/TotalPythoneering/3DGK-NightBreather/blob/54aaa461fb98c78705e5a9c5d4f7b9820de0eb7e/ESP-NightBreather3/main.py#L49)) to support RISC-V chips like the C3 and to expose light-sleep GPIO wake-ups on Xtensa chips. Older firmware builds won't have it at all.

* **Cross-chip pattern:** If you are writing code meant to run across different ESP32 variants, check for the attribute dynamically with ```hasattr(esp32, "wake_on_ext1")``` vs. ```hasattr(esp32, "wake_on_gpio")```.

---

## Deployment
1. Flash MicroPython onto your ESP32-C board.
2. Copy the code under either folder into the root directory of the board using Thonny, `mpremote`, `ampy`, (et. al.)
3. Set `DEBUG = False` in `main.py` once testing is complete so `machine.deepsleep()` engages automatically.
4. Adjust [timings in `main.py`](https://github.com/TotalPythoneering/3DGK-NightBreather/blob/45072d1390dd498b9fcabc49ec89c861fa24eca8/ESP-NightBreather3/main.py#L12) as desired.
