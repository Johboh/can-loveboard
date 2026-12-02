# can-loveboard

Custom CAN bus replacement PCB for the Prusa CORE One / MK4S Nextruder LoveBoard, allowing a stock Nextruder to run on any Klipper or Kalico printer (Voron, Sovol Zero, RatRig, custom builds, etc.) with Katapult over CAN.

It is initially being developed for a Sovol Zero, but the PCB and toolhead configuration are printer-agnostic and only the mechanical X-carriage mount differs per printer.

Instead of the stock 20+ wire umbilical and MCU-less pass-through board, this PCB puts an STM32G0B1, TMC2209, CS1237, LIS2DW12, TJA1051, and 24V-to-5V buck directly on the toolhead while keeping the stock Molex connector pinouts so Nextruder parts plug in without re-crimping.

## Status

Work in progress.

- Schematic (`hardware/v1`): drafted in KiCad 10.0.8, passes ERC with 0 errors/warnings.
- PCB layout (`hardware/v1`): single-sided `F.Cu` placement of all 172 footprints and full 4-layer routing complete (`In1.Cu` solid unbroken `GND` plane, `In2.Cu` `+24V` power core + quiet `GNDA` analog island, `F.Cu`/`B.Cu` signals), passing KiCad 10 DRC with **0 errors**, **0 unconnected items**, and **0 schematic parity errors**.
- Firmware / Kalico config (`config/`): not added yet.
- Mechanical mounts (Sovol Zero X-carriage / cover): not added yet.

Not yet fabricated or tested on a printer.

| Top (`F.Cu` / `F.SilkS`) | Bottom (`B.SilkS` Pinout Legend) |
| :---: | :---: |
| ![CAN Bus LoveBoard v1 Top](hardware/v1/bom/can-loveboard_v1_pcb_top.png) | ![CAN Bus LoveBoard v1 Bottom](hardware/v1/bom/can-loveboard_v1_pcb_bottom.png) |

## Overview

- **Umbilical:** 4 wires via vertical `XT30(2+2)` (`24V`, `GND`, `CAN-H`, `CAN-L`), plus vertical USB-C (`GT-USB-7051A`) for Katapult DFU flashing or native USB Klipper operation
- **MCU:** `STM32G0B1CCU7` (`UFQFPN-48`, `256 KB` Flash, `144 KB` RAM, `-40..+105 °C`, native FDCAN + USB FS; pin-compatible with `CBU6`/`CEU6`)
- **Extruder driver:** `TMC2209-LA-T` (single-wire UART, `0.10 Ω` 1% `1206` Basic sense resistors)
- **Load cell ADC:** `CS1237` (`SOIC-8`, 24-bit sigma-delta ADC on dedicated `PB6`/`PB7` 2-wire interface, ratiometric on `3.3V` analog rail, `10 nF`/`1 nF` `NP0/C0G` anti-aliasing filter)
- **Accelerometer:** `LIS2DW12TR-MS` (dedicated local `SPI1` on `PA4–PA7`)
- **CAN transceiver:** `TJA1051TK/3/1J` (`HVSON-8`) + `H24VNT2B` + selectable `120 Ω` Basic termination (`R5 = 120 Ω`, `R6 = 0 Ω`, `JP1`; pads for optional `C20` split termination)
- **Power:** `ZD015PG-C` (`-40 V` reverse-polarity P-FET) + `LMR51430XFDDCR` (24V -> 5.1V 3A, 500 kHz FPWM) + `AP2112K-3.3` with USB/5V Schottky diode-OR
- **Stock Nextruder headers (all 8 Molex SMT populated by JLCPCB):** Micro-Fit heater (`P1`, `SN74AHCT1G125DCKR` 5V gate driver + `WSD4070DN33` + `B5819W` flyback), hotend/heatbreak NTCs (`J1`, `J12`), Hall filament sensor (`J2`, ADC + `LMV321` comparator), load cell (`J14`), extruder motor (`J4`), and 5V 3-pin vertical high-side print/heatsink fans (`J5`, `J6`)
- **Extra THT headers (included in BOM with LCSC codes; toggle in JLCPCB UI):** vertical inline `XT30PB(2+2)-M` (`J7`), 3-pin `2.54 mm` JST-XH X-endstop (`J10`, `PB2`), 3-pin `2.54 mm` JST-XH 24V high-side aux fan + tach (`J11`, `PB14`/`PB3`), `1.27 mm` SWD (`J9`), CAN termination jumper (`JP1`)
- **Target assembly:** Single-sided `F.Cu` assembly (`63` unique lines / `169` populated parts: `30` Basic + `7` Preferred + `22` Extended SMT lines + `4` THT lines, `C20` DNP; 4-layer, `1.6 mm`, `1 oz` outer / `0.5 oz` inner, Lead-Free HASL). For JLCPCB Economic PCBA, simply uncheck the 4 THT lines (`J7`, `J9`, `J10`/`J11`, `JP1`) on JLCPCB's BOM review screen and hand-solder them, or leave them enabled under Standard PCBA.

## Repository Layout

- `hardware/v1/` - KiCad 10.0.8 project, custom symbols/footprints, official manufacturer 3D STEP models (`3dmodels/`), schematic PDF, full board 3D STEP (`bom/can-loveboard_v1.step`), PCB renders, and BOM CSVs (see [hardware/README.md](hardware/README.md) for connector pinouts and MCU pin mapping)
- `config/` - Kalico / Katapult configuration files (planned)

## References & Credits

Connector part numbers, pinouts, fan drive topology, and Nextruder mechanical clearances were cross-checked against Prusa Research's published schematics, firmware, and community CAD assembly. All schematics and PCB files in this repository are original designs.

- **Prusa Schematics (CC BY-SA 4.0):**
  - [FDM-MK4-LoveBoard-38.pdf](https://www.prusa3d.com/downloads/Electronics_drawings/FDM-MK4-LoveBoard-38.pdf): Stock Nextruder LoveBoard connector part numbers & Pin-1 assignments (shared across MK4, MK4S, and CORE One)
  - [FDM-xBUDDY-44.pdf](https://www.prusa3d.com/downloads/Electronics_drawings/FDM-xBUDDY-44.pdf): Mainboard `extruder` sheet (5 V high-side fan PWM/tach, thermistor, heater, and load cell interface)
  - [FDM-XL-MKx-FilamentSens-45.pdf](https://www.prusa3d.com/downloads/Electronics_drawings/FDM-XL-MKx-FilamentSens-45.pdf): Nextruder `A1304ELHLX-T` linear Hall filament sensor schematic
- **Prusa Firmware:**
  - [Prusa-Firmware-Buddy](https://github.com/prusa3d/Prusa-Firmware-Buddy): Hardware pin definitions (`hwio_pindef.h`) and peripheral behavior
- **Nextruder / CORE One Mechanical CAD:**
  - [Prusa CORE One L Full CAD Assembly (Printables)](https://www.printables.com/model/1520379-prusa-core-one-l-full-cad-assembly): Used to verify PCB outline, mounting hole alignment, and connector / umbilical clamp clearances

## License

- Hardware (`hardware/`): [CERN-OHL-W-2.0](hardware/LICENSE) (CERN Open Hardware Licence Version 2 - Weakly Reciprocal)
- Firmware / printer configs (`config/`): [MIT](config/LICENSE)
