# Custom CAN Bus LoveBoard (Prusa CORE One / MK4S Nextruder)

Drop-in CAN bus replacement PCB for the Prusa CORE One / MK4S Nextruder LoveBoard, allowing a stock Nextruder to run on any Klipper/Kalico printer (Voron, Sovol Zero, RatRig, etc.) with Katapult over a 4-wire `XT30(2+2)` umbilical (`24V`, `GND`, `CAN-H`, `CAN-L`). Only the mechanical X-carriage mount is printer-specific.

## Manufacturing & Design Targets (`v1`)
- **EDA:** KiCad 10.0.8 (`v1/can-loveboard.kicad_pro`)
- **Assembly:** Strictly **single-sided Top (`F.Cu`) SMT** for JLCPCB **Economic PCBA**: `56` unique SMT lines / `160` SMT parts (`27` Basic + `6` Preferred + `23` Extended, `C20` DNP), **including all 8 stock Nextruder Molex SMT connectors** (`P1`, `J1`, `J2`, `J4`, `J5`, `J6`, `J12`, `J14`). All `7` manual through-hole headers (`J7` on `F.Cu` + `J8`, `JP1`, `JP2`, `J9`, `J10`, `J11` on `B.Cu`) are exported in a dedicated `v1/fab/can-loveboard_v1_manual_tht_lcsc_bom.csv` (`5` LCSC lines) for 1 combined loose-parts order on LCSC, avoiding JLCPCB Standard 2-sided THT surcharges.
- **Mechanical Clearances (Verified vs. Official Prusa STEP CAD):**
  - `F.Cu` faces inward toward `CXL_Loveboard_mount_A4_v11` (`2.50 mm` standoff, `1.90 mm` local rib). `L1` (`3.0 mm` buck inductor) sits in the open Main Cable bay (`3.1–6.2 mm` clear of the diagonal bracket plate); all parts under the bracket are `<= 1.75 mm` tall.
  - `B.Cu` faces outward into `C1L_PRINTHEAD_COVER_REAR_E1_v5` (`+8.90 mm` cavity). All `6` `B.Cu` THT headers (`J8`, `JP2`, `J9`, `JP1`, `J10`, `J11`) have `0` collisions with the stock rear cover walls/ribs; `J10` (`ENDSTOP`) and `J11` (`24V FAN`) are aligned side-by-side at `Y = 8.80 mm` for a clean modified rear-cover cable cutout.
- **Official Footprints & 3D Models:** Custom footprints (`Molex 502584-0260`/`0360` vertical CLIK-Mate `7.40 mm` depth and inline `Amass XT30PB(2+2)-M` `5.20 x 15.50 mm`) match official manufacturer sales drawings (`5025840000-SD` Rev D and Amass `C19268029`), with tracked official `.step` models in `v1/3dmodels/` so every component renders in KiCad 3D and exports to `v1/bom/can-loveboard_v1.step`.
- **Stackup:** 4-layer, 1.6 mm, 1 oz outer / 0.5 oz inner (`JLC04161H-7628`), Lead-Free HASL finish (`F.Cu` / `In1.Cu` 100% solid `GND` / `In2.Cu` `PWR` / `B.Cu`), Economic PCBA eligible and enables `4 mil` (`0.10 mm`) `0.5 mm`-QFN fanout.
- **Thermal Rating:** High-temp MCU (`STM32G0B1CCU7`, `-40..+105 °C`), `X7R`/`X6S`/`C0G/NP0` MLCCs (no electrolytics, no `Y5V`/`Z5U`).

## Verified Stock Nextruder Connectors
All connector part numbers and Pin-1 assignments were verified against Prusa's official `FDM-MK4-LoveBoard-38.pdf`, `FDM-xBUDDY-44.pdf`, `FDM-XL-MKx-FilamentSens-45.pdf`, and `Prusa-Firmware-Buddy` (`hwio_pindef.h`):

| Ref | Function | Molex P/N | Type | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|---|---|---|
| `P1` | Hotend Heater (24 V) | `43650-0212` | Micro-Fit 3.0 R/A 2p | `+24V` | `HEATER_GND` (`PB13`) | - | - |
| `J1` | Hotend Thermistor | `502584-0260` | CLIK-Mate 1.5 Vert 2p | `TH_HOT` (`PA0`) | `GND` | - | - |
| `J12` | Heatbreak Thermistor | `502584-0260` | CLIK-Mate 1.5 Vert 2p | `TH_HB` (`PA1`) | `GND` | - | - |
| `J2` | Hall Filament Sensor (`A1304`) | `502585-0370` | CLIK-Mate 1.5 R/A 3p | `+3V3_ANA` | `FIL_OUT` (`PA3` + `PB12`) | `GND` | - |
| `J14` | Load Cell (Strain Gauge) | `502585-0470` | CLIK-Mate 1.5 R/A 4p | `EXC+` (`+3V3_ANA`) | `EXC-` (`GND`) | `SIG-` (`AINN`) | `SIG+` (`AINP`) |
| `J4` | Extruder Stepper Motor | `502585-0470` | CLIK-Mate 1.5 R/A 4p | `E_A2` | `E_A1` | `E_B1` | `E_B2` |
| `J5` | **Print Fan (5 V, 3-pin)** | `502584-0360` | CLIK-Mate 1.5 Vert 3p | `GND` | `+5V_PWM` (`PA8`) | `PFAN_TACH` (`PA10`) | - |
| `J6` | **Heatsink Fan (5 V, 3-pin)** | `502584-0360` | CLIK-Mate 1.5 Vert 3p | `GND` | `+5V_PWM` (`PA9`) | `HFAN_TACH` (`PB9`) | - |

### Manual THT Headers (Separate LCSC Loose-Parts BOM)
- **`J7` (`XT30PB(2+2)-M`, THT `C19268029`, mounted on `F.Cu`):** Vertical inline umbilical `+24V`, `GND`, `CAN_H`, `CAN_L` in the open Main Cable bay.
- **`J8` (`B4B-XH-A`, THT `C144395`, mounted on `B.Cu`):** Keyed 4-pin `2.50 mm` JST-XH USB flashing header (`1:5V`, `2:D-`, `3:D+`, `4:GND`) for initial Katapult DFU flashing (`SRV05-4` ESD).
- **`JP2` (`2.54 mm 1x2`, THT `C53055672`, mounted on `B.Cu`):** USB DFU `BOOT0` jumper (`+3V3` via `R53` `1 kΩ` to `PA14-BOOT0`/`SWCLK`; install shunt and plug `J8` USB to enter ROM DFU bootloader).
- **`J9` (`1.27 mm 1x5`, THT `C22438102`, mounted on `B.Cu`):** SWD debug/recovery (`3V3`, `SWDIO`, `SWCLK`, `NRST`, `GND`).
- **`J10` (`B3B-XH-A`, THT `C144394`, mounted on `B.Cu`):** Optional 3-pin `2.50 mm` JST-XH X-endstop (`+3V3`, `GND`, `PB2`).
- **`J11` (`B3B-XH-A`, THT `C144394`, mounted on `B.Cu`):** Optional 24 V 3-pin `2.50 mm` JST-XH high-side auxiliary fan + tach (`GND`, `+24V_PWM` via `AO3401A` on `PB14`, `TACH` on `PB3`).
- **`JP1` (`2.54 mm 1x2`, THT `C53055672`, mounted on `B.Cu`):** CAN `120 Ω` termination jumper (`R5 = 120 Ω`, `R6 = 0 Ω`; install shunt on end-of-bus toolhead).

## Master STM32G0B1CCU7 Pinout
| Pin | Signal | Target |
|---|---|---|
| `PF0`, `PF1` | `HSE_IN`, `HSE_OUT` | `12 MHz` crystal (`3225`, JLCPCB Basic `C9002`) |
| `PF2` | `NRST` | `100 nF` POR capacitor (`C28`) + SWD (`J9`) |
| `PA14-BOOT0` | `BOOT0` / `SWCLK` | `10 kΩ` pull-down (`R10`) + DFU recovery jumper (`JP2` on `B.Cu`, `1 kΩ` `R53` in series to `+3V3`); `PB8` unused. Pin is only sampled as `BOOT0` when option bit `nBOOT_SEL = 0` (empty-flash boot works regardless) |
| `PB0`, `PB1` | `CAN_RX`, `CAN_TX` | `TJA1051TK/3/1J` (`FDCAN2`) + `H24VNT2B` ESD |
| `PA11`, `PA12` | `USB_DM`, `USB_DP` | 4-pin JST-XH USB flashing header (`J8` on `B.Cu`) + `SRV05-4` ESD (`U9`) |
| `PA13`, `PA14` | `SWDIO`, `SWCLK` | `J9` (SWD on `B.Cu`) |
| `PA5`, `PA6`, `PA7` | `SPI1_SCK/MISO/MOSI` | Dedicated local SPI bus: `LIS2DW12TR-MS` |
| `PA4` | `ACC_CS` | `LIS2DW12TR-MS` CS |
| `PB6`, `PB7` | `LC_SCLK`, `LC_DOUT` | `CS1237` 24-bit Load Cell ADC (`SCLK` & `DRDY/DOUT`, Klipper `sensor_type: cs1237`) |
| `PD0`, `PD1`, `PD2` | `E_STEP`, `E_DIR`, `E_EN` | `TMC2209-LA-T` |
| `PA15` | `E_UART` | `TMC2209` `PDN_UART` via `1 kΩ` |
| `PB13` | `HEATER_PWM` | `SN74AHCT1G125DCKR` 5 V gate driver -> `WSD4070DN33` 24 V heater MOSFET (`P1`) + `B5819W` flyback |
| `PA8`, `PA10` | `PFAN_PWM`, `PFAN_TACH` | 5 V high-side Print Fan (`J5`) |
| `PA9`, `PB9` | `HFAN_PWM`, `HFAN_TACH` | 5 V high-side Heatsink Fan (`J6`) |
| `PB14`, `PB3` | `AUXFAN_PWM`, `AUXFAN_TACH` | Optional 24 V 3-pin high-side Aux Fan (`J11` on `B.Cu`) |
| `PA0`, `PA1`, `PA2` | `TH_HOT`, `TH_HB`, `TH_PCB` | `100 kΩ` NTCs (`4.7 kΩ` 1% Basic pull-ups) |
| `PA3`, `PB12` | `FIL_ANA`, `FIL_TRIG` | Hall filament sensor ADC tap + `LMV321IDBVR` comparator |
| `PB2` | `X_ENDSTOP` | Optional Sovol Zero X-endstop (`J10` on `B.Cu`) |
| `PC13` | `STAT_LED` | Heartbeat / Katapult status LED (`D6`, WHITE Basic `C2290`) |

## Outputs & BOM Files (`v1/bom/` & `v1/fab/`)
- `v1/bom/can-loveboard_v1_schematic.pdf` - Complete 6-sheet schematic PDF.
- `v1/bom/can-loveboard_v1_pcb_top.png` - Top-side (`F.Cu`) routed 3D PCB render.
- `v1/bom/can-loveboard_v1_pcb_bottom.png` - Bottom-side (`B.Cu`) routed 3D PCB & outward THT connector render.
- `v1/bom/can-loveboard_v1.step` - Full 3D board + component STEP assembly for mechanical CAD clearance checks.
- `v1/fab/can-loveboard_v1_gerbers.zip` - 14-file Protel + Excellon Gerber archive for JLCPCB.
- `v1/fab/can-loveboard_v1_jlcpcb_bom.csv` & `can-loveboard_v1_jlcpcb_cpl.csv` - 100% Top-side Economic SMT BOM/CPL (`56` lines / `160` SMT parts, zero THT/Bottom surcharge).
- `v1/fab/can-loveboard_v1_manual_tht_lcsc_bom.csv` - Combined LCSC BOM for the `7` manual THT headers (`5` LCSC lines).
- `v1/bom/can-loveboard_full_bom.csv` - Complete component-by-component reference table.
