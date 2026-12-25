# Hardware

Hardware designed and built by **Ilham Purnomo**.

The system has two devices: the **tank unit**, mounted at the water tank, and the **Desk Transceiver**, a USB stick-style receiver plugged into the computer. It went through two generations.

| | v1 prototype (Aug–Sep 2024) | v2 final (Nov–Dec 2024) |
|---|---|---|
| Tank unit MCU | ATmega1284P (DIP-40) | ATmega1284P (SMD), custom PCB |
| GSM module | SIM900 | SIM800L |
| Desk receiver | Arduino Nano carrier board | Custom USB PCB |
| Enclosure | Panel box | 3D-printed cases |
| Design files in this repo | PCB and enclosure | Receiver case only |

> The KiCad files here are the **v1 prototype**. The design files for the v2 PCBs and the v2 tank unit case are not included in this repository.

## Components

| Part | Function |
|---|---|
| ATmega1284P, 16 MHz | Microcontroller |
| DS18B20 | Water temperature |
| PH-4502C module | pH |
| Analog TDS sensor | Total dissolved solids, 0–1000 ppm |
| AJ-SR04M ultrasonic | Water level, 20 cm minimum range |
| u-blox NEO-6M | GPS location |
| SIM800L | SMS communication |
| Solar panel + 12 V charge controller, or 9–12 VDC adapter | Power |
| LM2596S, AMS1117-3.3 | Voltage regulators (shown on the v1 schematic) |

## Pin Mapping (as used by the firmware)

Arduino pin numbers follow the MightyCore *Standard* pinout.

### Tank Unit

| Signal | Pin |
|---|---|
| pH sensor | A0 |
| TDS sensor | A1 |
| Ultrasonic TRIG / ECHO | D2 / D3 |
| DS18B20 | D4 |
| GPS (MCU RX / TX) | D12 / D13 |
| SIM800L (MCU RX / TX) | D14 / D15 |
| Indicator LED | D20 |

### Desk Transceiver

| Signal | Pin |
|---|---|
| SIM800L (MCU RX / TX) | D3 / D4 |
| Indicator LED | D20 |
| Serial to computer | 19200 baud |

## v2 Final

| Mainboard | Sensor shield |
|---|---|
| <img src="images/device/pcb-mainboard.jpg" width="380"> | <img src="images/device/pcb-sensor-shield.jpg" width="380"> |
| **Receiver PCB, top** | **Receiver PCB, bottom** |
| <img src="images/device/pcb-receiver-top.jpg" width="380"> | <img src="images/device/pcb-receiver-bottom.jpg" width="380"> |
| **Tank unit internals** | **Desk Transceiver internals** |
| <img src="images/device/tank-unit-internals.jpg" width="380"> | <img src="images/device/desk-transceiver-internals.jpg" width="380"> |
| **Assembly** | **Sensor testing** |
| <img src="images/device/assembly.jpg" width="380"> | <img src="images/device/sensor-testing.jpg" width="380"> |

Receiver case files: [`hardware/v2-final/enclosure`](../hardware/v2-final/enclosure).

## v1 Prototype

| Panel box | Inside the panel box |
|---|---|
| <img src="images/device/v1-panel-box.jpg" width="380"> | <img src="images/device/v1-panel-internals.jpg" width="380"> |
| **System test** | **Home-made PCB** |
| <img src="images/device/v1-system-test.jpg" width="380"> | <img src="images/device/v1-pcb.jpg" width="380"> |
| **PCB render, top** | **PCB render, bottom** |
| <img src="images/hardware/v1-pcb-render-top.png" width="380"> | <img src="images/hardware/v1-pcb-render-bottom.png" width="380"> |

- Tank unit PCB (KiCad), [schematic](../hardware/v1-prototype/pcb-tank-unit/schematic.pdf), and layouts: [`hardware/v1-prototype/pcb-tank-unit`](../hardware/v1-prototype/pcb-tank-unit)
- Receiver PCB (KiCad): [`hardware/v1-prototype/pcb-receiver`](../hardware/v1-prototype/pcb-receiver)
- 3D models (STL, STEP, Fusion 360): [`hardware/v1-prototype/enclosure`](../hardware/v1-prototype/enclosure)

## Lesson Learned

The voltage regulator first chosen for the tank unit PCB could not supply two modules at once, so an external regulator had to be added.
