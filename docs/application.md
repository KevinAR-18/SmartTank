# Desktop Application

Built with Python 3.12, PySide6 (Qt), pyqtgraph, and pyserial. See the [README](../README.md#running-the-app) to run it.

## Pages

**Dashboard**
- Temperature, TDS, pH, and water level cards with their status.
- Tank location map (requires internet on the computer).
- Location selector and **Update Data** button.

**Information** (☰ button)
- Desk Transceiver connection and data logging status. Serial ports are checked every 5 seconds.
- Add and delete pairs of tank SIM number and location.
- Device information, sensor information, last 10 records, and charts.

## Status Labels

The labels appear in Indonesian in the app; the English meaning is in parentheses.

| Parameter | Ranges and labels |
|---|---|
| TDS (ppm) | <100 Sangat Baik (excellent), <300 Baik (good), <600 Cukup Baik (fair), <800 Kurang Baik (poor), ≥800 Tercemar (contaminated) |
| Temperature (°C) | <10 Dingin (cold), <20 Sejuk (cool), <30 Normal, <40 Hangat (warm), <50 Panas (hot), ≥50 Sangat Panas (very hot) |
| pH | <2 Sangat Asam (very acidic), <6 Asam (acidic), <8 Netral (neutral), <14 Basa (alkaline), 14 Sangat Basa (very alkaline) |

## Data Storage

All files are in `desktop/database`. The contents in this repository are samples only.

| File | Contents |
|---|---|
| `sensor_data.csv` | `Timestamp,Latitude,Longitude,PH,TDS,Suhu,Water Level` (`Suhu` = temperature) |
| `lokasi_data.json` | List of location names |
| `data_nomor.json` | List of SIM numbers, in the same order as the locations |

## Fonts

The original fonts are not included because of their licenses. The app falls back to system fonts automatically. To match the screenshots, place these files in `desktop/font/`:

`ARIAL.TTF`, `GOBOLD UPLOW.OTF`, `ALTEHAASGROTESKREGULAR.TTF`, `MONDAPICK.TTF`, `FRAMDCN.TTF`

## Building the `.exe`

From the `desktop` folder:

```powershell
pip install pyinstaller
```

```powershell
pyinstaller SmartTank.spec
```

The app reads `database`, `images`, and `font` from the working directory, so copy those three folders next to `SmartTank.exe`. The version distributed to users was packaged as an installer with InstallForge.
