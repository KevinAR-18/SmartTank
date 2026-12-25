# Smart Tank — Water Tank Monitoring System

A device that monitors water quality and water level in a storage tank over **SMS (GSM)**, paired with a desktop application. No internet is needed at the tank site, only cellular coverage.

Built during an MBKM internship at Helber Elektronika Indonesia (September 2024 – January 2025).

<p align="center">
  <img src="docs/images/device/hero-tank-unit-and-receiver.jpg" alt="Smart Tank tank unit and Desk Transceiver" width="640">
</p>

Internship report title: *Solar PV and ATmega1284P Based Water Tank Monitoring System with Sensor Integration, GSM Communication, and a PyQt-Based Application Interface*.

## App Demo

![Smart Tank app demo](docs/images/demo.gif)

> The demo and screenshots use **sample data** (not real measurements) and were captured without the hardware connected. The application interface is in Indonesian.

## Features

- On-demand monitoring of **temperature**, **pH**, **TDS**, and **water level**.
- Automatic status label for each parameter and a color-coded water level bar.
- Tank location shown on Google Maps.
- Multiple tanks: save pairs of SIM number and location name.
- Measurement history stored as CSV and displayed as tables and charts.

## How It Works

```mermaid
flowchart LR
    S["Temperature, pH, TDS,<br>ultrasonic, GPS sensors"] --> T["Tank Unit<br>ATmega1284P + SIM800L"]
    T <-->|SMS| R["Desk Transceiver<br>USB + SIM800L"]
    R <-->|Serial 19200| A["Desktop App<br>PySide6"]
    A --> D[("CSV / JSON")]
```

1. The user picks a location and presses **Update Data**.
2. The app sends the tank's SIM number to the Desk Transceiver over serial.
3. The Desk Transceiver sends an `ON` SMS to the tank unit.
4. The tank unit replies with `latitude,longitude,pH,TDS,temperature,level`.
5. The Desk Transceiver forwards it as `[DATA]:...`, and the app displays and stores it.

## Screenshots

| Dashboard | Device Information |
|---|---|
| ![Dashboard](docs/images/app/dashboard.png) | ![Device information](docs/images/app/info-alat.png) |
| **Measurement History** | **Sensor Information** |
| ![Measurement history](docs/images/app/riwayat-data.png) | ![Sensor information](docs/images/app/info-sensor.png) |
| **pH Chart** | **Water Level Chart** |
| ![pH chart](docs/images/app/grafik-ph.png) | ![Water level chart](docs/images/app/grafik-water-level.png) |

## Hardware

Hardware designed and built by **Ilham Purnomo**.

| Complete system | Tank unit |
|---|---|
| <img src="docs/images/device/system-overview.jpg" width="380"> | <img src="docs/images/device/tank-unit.jpg" width="380"> |
| **Tank unit switches and LEDs** | **Inside the tank unit** |
| <img src="docs/images/device/tank-unit-controls.jpg" width="380"> | <img src="docs/images/device/tank-unit-internals.jpg" width="380"> |
| **Desk Transceiver** | **Desk Transceiver powered on** |
| <img src="docs/images/device/desk-transceiver.jpg" width="380"> | <img src="docs/images/device/desk-transceiver-active.jpg" width="380"> |
| **Mainboard PCB** | **Sensor shield PCB** |
| <img src="docs/images/device/pcb-mainboard.jpg" width="380"> | <img src="docs/images/device/pcb-sensor-shield.jpg" width="380"> |

The device started as a panel box prototype (v1) and was later redesigned into compact 3D-printed units with custom PCBs (v2). Photos of both are in [docs/hardware.md](docs/hardware.md).

Main components: ATmega1284P, SIM800L, DS18B20, PH-4502C pH module, analog TDS sensor, AJ-SR04M ultrasonic sensor, NEO-6M GPS, powered by a solar panel with a 12 V charge controller or a 9–12 VDC adapter. See [docs/hardware.md](docs/hardware.md) for details.

## Running the App

Requires Windows 10/11 and Python 3.12. Run from the `desktop` folder (PowerShell):

```powershell
cd desktop
```

```powershell
python -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

```powershell
pip install -r requirements.txt
```

```powershell
python main.py
```

The app opens without the hardware. To read real data, plug the Desk Transceiver into a USB port.

## Repository Structure

```
SmartTank/
├── desktop/     Desktop application (Python, PySide6)
├── firmware/    Tank unit and Desk Transceiver programs (Arduino)
├── hardware/    PCB (KiCad) and 3D enclosure designs (v1 and v2)
└── docs/        Documentation and images
```

## Documentation

| Document | Contents |
|---|---|
| [Hardware](docs/hardware.md) | Components, pin mapping, PCB, enclosure |
| [Firmware](docs/firmware.md) | Arduino IDE setup, upload, data format |
| [Application](docs/application.md) | Features, data storage, building the `.exe` |
| [User Guide](docs/user-guide.md) | Using the device from start to finish |

## Known Limitations

- Water level is sent in **cm** with a fixed tank height of 100 cm, so it only reads correctly as a percentage for a tank of that height.
- TDS temperature compensation still uses a fixed 25 °C.
- GPS reading is worth re-checking: GPS worked in the internship tests, but the firmware in this repo uses two `SoftwareSerial` ports without calling `listen()`, so the fallback coordinates may be sent instead.
- **Update Data** has no timeout; the app stops responding until the reply SMS arrives.
- No documented sensor accuracy or range test results.

## Notes

Phone numbers, coordinates, and real measurement data have been replaced with samples.

---

## Authors

**Stephanus Kevin Andika Rata**  
Desktop Application & Firmware  
Universitas Gadjah Mada  

Developed the PySide6 desktop application (monitoring dashboard, location management, data logging, history charts, and serial communication) and co-developed the device firmware.

Email: [kevinandika18@gmail.com](mailto:kevinandika18@gmail.com)

**Ilham Purnomo**  
Hardware & Firmware  
Universitas Gadjah Mada  

Built the device hardware, from the electronics and PCB to the assembled tank unit and Desk Transceiver, and co-developed the device firmware.

---

## Copyright

Copyright (c) 2024 **Stephanus Kevin Andika Rata** & **Ilham Purnomo**
