# Firmware

| Folder | Runs on |
|---|---|
| [`firmware/WaterTankTransceiver`](../firmware/WaterTankTransceiver/WaterTankTransceiver.ino) | Tank unit |
| [`firmware/DeskTransceiver`](../firmware/DeskTransceiver/DeskTransceiver.ino) | Desk Transceiver (USB, on the computer) |

Comments inside the source code are in Indonesian.

## Before Uploading

In `WaterTankTransceiver.ino`, set `nomorHP` to the **Desk Transceiver's** SIM number, because that is where the data is sent back:

```cpp
String nomorHP = "+62XXXXXXXXXXX";
```

If needed, also set the fallback coordinates in `readGPS()`.

## Arduino IDE Setup

1. Install Arduino IDE 2.x.
2. Install the USBasp driver with [Zadig](https://zadig.akeo.ie/).
3. Under **Preferences → Additional boards manager URLs**, add:
   `https://mcudude.github.io/MightyCore/package_MCUdude_MightyCore_index.json`
4. In **Boards Manager**, install **MightyCore** (version 3.0.3 was used).
5. In **Library Manager**, install **OneWire**, **DallasTemperature**, and **TinyGPSPlus**.

## Board Settings (Tank Unit)

| Menu | Value |
|---|---|
| Board | ATmega1284 |
| Variant | 1284P |
| Clock | External 16 MHz |
| BOD | 2.7V |
| Pinout | Standard |
| Programmer | USBasp |

Upload using the programmer: **Ctrl+Shift+U**.

## Communication Format

| Direction | Content |
|---|---|
| App → Desk Transceiver (serial, 19200) | Tank SIM number |
| Desk Transceiver → Tank unit (SMS) | `ON` (`OFF` only turns off the LED) |
| Tank unit → Desk Transceiver (SMS) | `lat,lon,pH,tds,temperature,level` |
| Desk Transceiver → App (serial) | `[DATA]:lat,lon,pH,tds,temperature,level` |

The Desk Transceiver takes the SMS body after the `+28"` text in the header, which is the WIB (UTC+7) timezone marker. Other timezones require changing this part.
