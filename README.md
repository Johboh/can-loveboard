# can-loveboard

Custom CAN bus replacement PCB for the Prusa CORE One / MK4S Nextruder LoveBoard, allowing a stock Nextruder to run on any Klipper or Kalico printer (Voron, Sovol Zero, RatRig, custom builds, etc.) with Katapult over CAN.

It is initially being developed for a Sovol Zero, but the PCB and toolhead configuration are printer-agnostic — only the mechanical X-carriage mount differs per printer.

Instead of the stock 20+ wire umbilical and MCU-less pass-through board, this PCB puts an STM32G0B1, TMC2209, ADS1220, LIS2DW12, TJA1051, and 24V-to-5V buck directly on the toolhead while keeping the stock Molex connector pinouts so Nextruder parts plug in without re-crimping.

## Status

Work in progress.

- Schematic (`hardware/v1`): drafted in KiCad 10.0.8, passes ERC.
- PCB layout: not routed yet.
- Firmware / Kalico config (`config/`): not added yet.
- Mechanical mounts (Sovol Zero X-carriage / cover): not added yet.

Not yet fabricated or tested on a printer.

## Overview

- **Umbilical:** 4 wires via `XT30(2+2)` (`24V`, `GND`, `CAN-H`, `CAN-L`)
- **MCU:** `STM32G0B1CBU6` (FDCAN + USB-C DFU for initial Katapult flash)
- **Extruder driver:** `TMC2209-LA-T` (single-wire UART)
- **Load cell ADC:** `ADS1220IPWR` (ratiometric on `3.3V` analog rail, shared `SPI1`)
- **Accelerometer:** `LIS2DW12TR` (shared `SPI1`)
- **Power:** `LMR33630ADDAR` (24V -> 5V 3A) + `AP2112K-3.3`
- **Stock Nextruder headers:** Micro-Fit heater (`P1`), hotend/heatbreak NTCs (`J1`, `J12`), Hall filament sensor (`J2`, ADC + `TLV3201` comparator), load cell (`J14`), extruder motor (`J4`), and 5V 3-pin high-side print/heatsink fans (`J5`, `J6`)
- **Extra optional headers (DNP):** 3-pin X-endstop (`J10`), 24V 2-pin aux fan (`J11`), SWD (`J9`), CAN termination jumper (`JP1`)
- **Target assembly:** JLCPCB single-sided SMT (4-layer, 1.6 mm, 2 oz outer / 0.5 oz inner, ENIG, components rated >= 105 C), connectors hand-soldered

## Repository Layout

- `hardware/v1/` - KiCad 10.0.8 project, custom symbols/footprints, schematic PDF, and BOM CSVs (see [hardware/README.md](hardware/README.md) for connector pinouts and MCU pin mapping)
- `config/` - Kalico / Katapult configuration files (planned)

## Reference & Credits

Connector part numbers and pinouts were cross-checked against Prusa Research's published `FDM-MK4-LoveBoard` (CC BY-SA 4.0), `FDM-xBUDDY`, `FDM-XL-MKx-FilamentSens` schematics, and `Prusa-Firmware-Buddy`. All schematics and PCB files in this repository are original designs.

## License

- Hardware (`hardware/`): [CERN-OHL-W-2.0](hardware/LICENSE) (CERN Open Hardware Licence Version 2 - Weakly Reciprocal)
- Firmware / printer configs (`config/`): [MIT](config/LICENSE)
