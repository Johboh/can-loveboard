# can-loveboard

Custom CAN bus replacement PCB for the Prusa CORE One / MK4S Nextruder LoveBoard, allowing a stock Nextruder to run on any Klipper or Kalico printer (Voron, Sovol Zero, RatRig, custom builds, etc.) with Katapult over CAN.

It is initially being developed for a Sovol Zero, but the PCB and toolhead configuration are printer-agnostic and only the mechanical X-carriage mount differs per printer.

Instead of the stock 20+ wire umbilical and MCU-less pass-through board, this PCB puts an STM32G0B1, TMC2209, CS1237, LIS2DW12, TJA1051, and 24V-to-5V buck directly on the toolhead while keeping the stock Molex connector pinouts so Nextruder parts plug in without re-crimping.

## Status

⚠️⚠️ __Work in progress! Do not order any PCBs or print anything yet, things are fully untested and changing!__ ⚠️⚠️

⚠️⚠️⚠️⚠️ WORKED PAUSED IN FAVOUR FOR https://github.com/Johboh/klipper-nextruder! ⚠️⚠️⚠️⚠️

- Schematic (`hardware/v1`): drafted in KiCad 10.0.8, passes ERC with 0 errors/warnings.
- PCB layout (`hardware/v1`): single-sided `F.Cu` SMT placement (`160` SMT parts) + `7` manual THT headers (`J7` on `F.Cu` + `6` outward-facing headers on `B.Cu` inside the `+8.90 mm` rear cover cavity) and full 4-layer routing complete (`In1.Cu` 100% solid unbroken `GND` plane, locked `1 oz` high-current power buses, `F.Cu`/`In2.Cu`/`B.Cu` signals), passing KiCad 10 DRC with **0 errors**, **0 unconnected items**, and **0 schematic parity errors**.
- Firmware / Klipper & Kalico config (`config/`): Katapult + Klipper/Kalico `make menuconfig` guide ([config/README.md](config/README.md)) and netlist-verified sample toolhead config ([config/toolhead.cfg](config/toolhead.cfg)) added.
- Mechanical CAD (`cad/`):
  - **Generic Nextruder parts ([`cad/README.md`](cad/README.md)):** Modified `C1L_PRINTHEAD_COVER_REAR_E1_v5` rear cover (`STEP` / `STL`) with precision cutouts for `can-loveboard v1`, plus a 2-piece support-free printable `5015` 5V part cooling mount and dual-side nozzle shroud (`cad/cooling_5015/`).
  - **Sovol Zero mount ([`cad/sovol_zero/README.md`](cad/sovol_zero/README.md)):** 2-piece CNC aluminum Sovol Zero -> Nextruder carriage in **`5.0 mm`** (`mount_5mm/`) and **`8.0 mm`** (`mount_8mm/`) uniform plate variants (individual + single-plate nested STEPs, 3D-printable fit-test / no-CNC PCCF STLs, raised X-endstop well above the nozzle, verified `0` hole clashes and `0` 3D collisions across X-homing and all 4 bed corners) and full colored 3D assembly example (`assembly_example/`).

Not yet fabricated or tested on a printer.

| Top (`F.Cu` / Inward Nextruder Side) | Bottom (`B.Cu` / Outward Rear Cover Side) |
| :---: | :---: |
| ![CAN Bus LoveBoard v1 Top](hardware/v1/bom/can-loveboard_v1_pcb_top.png) | ![CAN Bus LoveBoard v1 Bottom](hardware/v1/bom/can-loveboard_v1_pcb_bottom.png) |

## Known issues
- PCB issues identified (will document elsewhere or just fix)
- Cooling shroud is intefearing with mount.
- Cooling solution has poor fixation with nuts.
- We are mixing up the Core one vs core One L parts for the printhead cover. They are different and won't fit each other. We will instead provide a modified Core One (not L) PRINTHEAD COVER REAR R2 and LOVEBOARD MOUNT R2 (with built in spaces). This will have a top cable outlet, instead of angled as of now.
- ⚠️⚠️⚠️⚠️ PCB NEEDS REROUTING!
- The TVS diode is also not correct, and doesn't protect against shorts.

## Overview

- **Umbilical:** 4 wires via vertical `XT30(2+2)` (`24V`, `GND`, `CAN-H`, `CAN-L`) on `F.Cu` in the open Main Cable bay, plus a keyed 4-pin JST-XH USB flashing header (`J8`, `B4B-XH-A`) and `BOOT` jumper (`JP2`) on `B.Cu` for initial Katapult DFU flashing
- **MCU:** `STM32G0B1CCU7` (`UFQFPN-48`, `256 KB` Flash, `144 KB` RAM, `-40..+105 °C`, native FDCAN + USB FS; pin-compatible with `CBU6`/`CEU6`)
- **Extruder driver:** `TMC2209-LA-T` (single-wire UART, `0.10 Ω` 1% `1206` Basic sense resistors)
- **Load cell ADC:** `CS1237` (`SOIC-8`, 24-bit sigma-delta ADC on dedicated `PB6`/`PB7` 2-wire interface, ratiometric on `3.3V` analog rail, `10 nF`/`1 nF` `NP0/C0G` anti-aliasing filter)
- **Accelerometer:** `LIS2DW12TR-MS` (dedicated local `SPI1` on `PA4–PA7`)
- **CAN transceiver:** `TJA1051TK/3/1J` (`HVSON-8`) + `H24VNT2B` + selectable `120 Ω` Basic termination (`R5 = 120 Ω`, `R6 = 0 Ω`, `JP1`; pads for optional `C20` split termination)
- **Power:** `ZD015PG-C` (`-40 V` reverse-polarity P-FET) + `LMR51430XFDDCR` (24V -> 5.1V 3A, 500 kHz FPWM, `L1` placed in open left bay clear of Prusa mount plate) + `AP2112K-3.3` with USB/5V Schottky diode-OR
- **Stock Nextruder headers (all 8 Molex SMT populated by JLCPCB on `F.Cu`):** Micro-Fit heater (`P1`, `SN74AHCT1G125DCKR` 5V gate driver + `WSD4070DN33` + `B5819W` flyback), hotend/heatbreak NTCs (`J1`, `J12`), Hall filament sensor (`J2`, ADC + `LMV321` comparator), load cell (`J14`), extruder motor (`J4`), and 5V 3-pin vertical high-side print/heatsink fans (`J5`, `J6`)
- **Manual THT headers (`7` parts total, `1` combined LCSC order):** vertical inline `XT30PB(2+2)-M` (`J7`, mounted on `F.Cu` in the open Main Cable bay), plus `6` outward-facing `B.Cu` headers verified inside the `+8.90 mm` stock rear cover cavity: 4-pin `2.50 mm` JST-XH USB flashing (`J8`), `2.54 mm` `BOOT0` DFU jumper (`JP2`), `1.27 mm` SWD (`J9`), `2.54 mm` `120 Ω` CAN jumper (`JP1`), and side-by-side 3-pin `2.50 mm` JST-XH 24V high-side aux fan (`J11`, `PB14`/`PB3`) and X-endstop (`J10`, `PB2`)
- **Target assembly:** 100% single-sided `F.Cu` JLCPCB **Economic Top-Side SMT PCBA** (`56` unique SMT lines / `160` SMT parts: `27` Basic + `6` Preferred + `23` Extended, `C20` DNP; 4-layer, `1.6 mm`, `1 oz` outer / `0.5 oz` inner, Lead-Free HASL). The `7` hand-soldered THT headers (`5` LCSC lines) are split cleanly into `hardware/v1/fab/can-loveboard_v1_manual_tht_lcsc_bom.csv` to avoid JLCPCB Standard 2-sided THT surcharges.

## Repository Layout

- `hardware/v1/` - KiCad 10.0.8 project, custom symbols/footprints, official manufacturer 3D STEP models (`3dmodels/`), schematic PDF, full board 3D STEP (`bom/can-loveboard_v1.step`), PCB renders, BOM CSVs, and JLCPCB manufacturing package (`fab/`) (see [hardware/README.md](hardware/README.md) for connector pinouts and MCU pin mapping)
- `cad/` - Generic Nextruder CAD (modified Prusa CORE One L rear printhead cover `STEP`/`STL` and 2-piece printable `5015` 5V part cooling in `cooling_5015/`) plus printer-specific mounts in `cad/sovol_zero/` (`5.0 mm` and `8.0 mm` CNC carriage variants, Makera CNC guide, and full Sovol Zero assembly example) (see [cad/README.md](cad/README.md) and [cad/sovol_zero/README.md](cad/sovol_zero/README.md))
- `config/` - Katapult & Klipper/Kalico `make menuconfig` / flashing guide and netlist-verified sample `toolhead.cfg` (see [config/README.md](config/README.md))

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
