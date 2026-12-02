# Custom CAN Bus LoveBoard (Prusa CORE One / MK4S Nextruder)

Drop-in CAN bus replacement PCB for the Prusa CORE One / MK4S Nextruder LoveBoard, allowing a stock Nextruder to run on any Klipper/Kalico printer (Voron, Sovol Zero, RatRig, etc.) with Katapult over a 4-wire `XT30(2+2)` umbilical (`24V`, `GND`, `CAN-H`, `CAN-L`). Only the mechanical X-carriage mount is printer-specific.

## Manufacturing & Design Targets (`v1`)
- **EDA:** KiCad 10.0.8 (`v1/can-loveboard.kicad_pro`)
- **Assembly:** Strictly **single-sided** on front side (`F.Cu`), `63` unique lines / `169` populated parts (`30` Basic + `7` Preferred + `22` Extended SMT lines + `4` THT lines, `C20` DNP), **including all 8 stock Nextruder Molex SMT connectors** (`P1`, `J1`, `J2`, `J4`, `J5`, `J6`, `J12`, `J14`). All 5 through-hole headers (`J7`, `J9`, `J10`, `J11`, `JP1`) are populated in the schematic/3D model and included in the JLCPCB BOM with real LCSC codes: uncheck those 4 THT lines in JLCPCB's BOM review screen to stay on **Economic PCBA** (hand-solder THT), or leave them checked under **Standard PCBA**.
- **Official Footprints & 3D Models:** Custom footprints (`Molex 502584-0260`/`0360` vertical CLIK-Mate `7.40 mm` depth and inline `Amass XT30PB(2+2)-M` `5.20 x 15.50 mm`) match official manufacturer sales drawings (`5025840000-SD` Rev D and Amass `C19268029`), with tracked official `.step` models in `v1/3dmodels/` so every component renders in KiCad 3D and exports to `v1/bom/can-loveboard_v1.step`.
- **Stackup:** 4-layer, 1.6 mm, 1 oz outer / 0.5 oz inner (`JLC04161H-7628`), Lead-Free HASL finish (`F.Cu` / `GND` / `PWR` / `B.Cu`), Economic PCBA eligible and enables `4 mil` (`0.10 mm`) `0.5 mm`-QFN fanout.
- **Thermal Rating:** High-temp MCU (`STM32G0B1CCU7`, `-40..+105 °C`), `X7R`/`X6S`/`C0G/NP0` MLCCs (no electrolytics, no `Y5V`/`Z5U`).

## Verified Stock Nextruder Connectors
All connector part numbers and Pin-1 assignments were verified against Prusa's official `FDM-MK4-LoveBoard-38.pdf`, `FDM-xBUDDY-44.pdf`, `FDM-XL-MKx-FilamentSens-45.pdf`, and `Prusa-Firmware-Buddy` (`hwio_pindef.h`):

| Ref | Function | Molex P/N | Type | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|---|---|---|
| `P1` | Hotend Heater (24 V) | `43650-0212` | Micro-Fit 3.0 R/A 2p | `+24V` | `HEATER_GND` (`PB13`) | - | - |
| `J1` | Hotend Thermistor | `502584-0260` | CLIK-Mate 1.5 Vert 2p | `TH_HOT` (`PA0`) | `GNDA` | - | - |
| `J12` | Heatbreak Thermistor | `502584-0260` | CLIK-Mate 1.5 Vert 2p | `TH_HB` (`PA1`) | `GNDA` | - | - |
| `J2` | Hall Filament Sensor (`A1304`) | `502585-0370` | CLIK-Mate 1.5 R/A 3p | `+3V3_ANA` | `FIL_OUT` (`PA3` + `PB12`) | `GNDA` | - |
| `J14` | Load Cell (Strain Gauge) | `502585-0470` | CLIK-Mate 1.5 R/A 4p | `EXC+` (`+3V3_ANA`) | `EXC-` (`GNDA`) | `SIG-` (`AINN`) | `SIG+` (`AINP`) |
| `J4` | Extruder Stepper Motor | `502585-0470` | CLIK-Mate 1.5 R/A 4p | `E_B1` | `E_B2` | `E_A2` | `E_A1` |
| `J5` | **Print Fan (5 V, 3-pin)** | `502584-0360` | CLIK-Mate 1.5 Vert 3p | `GND` | `+5V_PWM` (`PA8`) | `PFAN_TACH` (`PA10`) | - |
| `J6` | **Heatsink Fan (5 V, 3-pin)** | `502584-0360` | CLIK-Mate 1.5 Vert 3p | `GND` | `+5V_PWM` (`PA9`) | `HFAN_TACH` (`PB9`) | - |

### Extra Headers (THT Headers Included in BOM; Toggle in JLCPCB UI)
- **`J7` (`XT30PB(2+2)-M`, THT `C19268029`):** Vertical inline umbilical `+24V`, `GND`, `CAN_H`, `CAN_L`.
- **`J8` (`GT-USB-7051A`, SMT `C2843970`):** Vertical USB-C for Katapult DFU flashing or native USB Klipper operation (clears Nextruder umbilical clamp).
- **`J9` (`1.27 mm 1x5`, THT `C22438102`):** SWD debug/recovery (`3V3`, `SWDIO`, `SWCLK`, `NRST`, `GND`).
- **`J10` (`B3B-XH-A`, THT `C144394`):** Optional 3-pin `2.54 mm` JST-XH X-endstop (`+3V3`, `GND`, `PB2`).
- **`J11` (`B3B-XH-A`, THT `C144394`):** Optional 24 V 3-pin `2.54 mm` JST-XH high-side auxiliary fan + tach (`GND`, `+24V_PWM` via `AO3401A` on `PB14`, `TACH` on `PB3`).
- **`JP1` (`2.54 mm 1x2`, THT `C53055672`):** CAN 120 Ω split termination jumper (install on end-of-bus toolhead).

## Master STM32G0B1CCU7 Pinout
| Pin | Signal | Target |
|---|---|---|
| `PF0`, `PF1` | `HSE_IN`, `HSE_OUT` | `12 MHz` crystal (`3225`, JLCPCB Basic `C9002`) |
| `PF2` | `NRST` | Reset button (`SW2`, `TS-1088-AR02016` Basic) + SWD |
| `PB8` | `BOOT0` | `10 kΩ` pull-down + DFU recovery button (`SW1`, `TS-1088-AR02016` Basic) |
| `PB0`, `PB1` | `CAN_RX`, `CAN_TX` | `TJA1051TK/3/1J` (`FDCAN2`) + `H24VNT2B` ESD |
| `PA11`, `PA12` | `USB_DM`, `USB_DP` | Vertical USB-C (`J8`, `GT-USB-7051A`) + `SRV05-4` ESD |
| `PA13`, `PA14` | `SWDIO`, `SWCLK` | `J9` (SWD) |
| `PA5`, `PA6`, `PA7` | `SPI1_SCK/MISO/MOSI` | Dedicated local SPI bus: `LIS2DW12TR-MS` |
| `PA4` | `ACC_CS` | `LIS2DW12TR-MS` CS |
| `PB6`, `PB7` | `LC_SCLK`, `LC_DOUT` | `CS1237` 24-bit Load Cell ADC (`SCLK` & `DRDY/DOUT`, Klipper `sensor_type: cs1237`) |
| `PD0`, `PD1`, `PD2` | `E_STEP`, `E_DIR`, `E_EN` | `TMC2209-LA-T` |
| `PA15` | `E_UART` | `TMC2209` `PDN_UART` via `1 kΩ` |
| `PB13` | `HEATER_PWM` | `SN74AHCT1G125DCKR` 5 V gate driver → `WSD4070DN33` 24 V heater MOSFET (`P1`) + `B5819W` flyback |
| `PA8`, `PA10` | `PFAN_PWM`, `PFAN_TACH` | 5 V high-side Print Fan (`J5`) |
| `PA9`, `PB9` | `HFAN_PWM`, `HFAN_TACH` | 5 V high-side Heatsink Fan (`J6`) |
| `PB14`, `PB3` | `AUXFAN_PWM`, `AUXFAN_TACH` | Optional 24 V 3-pin high-side Aux Fan (`J11`, DNP) |
| `PA0`, `PA1`, `PA2` | `TH_HOT`, `TH_HB`, `TH_PCB` | `100 kΩ` NTCs (`4.7 kΩ` 1% Basic pull-ups) |
| `PA3`, `PB12` | `FIL_ANA`, `FIL_TRIG` | Hall filament sensor ADC tap + `LMV321IDBVR` comparator |
| `PB2` | `X_ENDSTOP` | Optional Sovol Zero X-endstop (`J10`, DNP) |
| `PC13` | `STAT_LED` | Heartbeat / Katapult status LED (`D6`, WHITE Basic `C2290`) |

## Outputs & BOM Files (`v1/bom/`)
- `v1/bom/can-loveboard_v1_schematic.pdf` - Complete 6-sheet schematic PDF.
- `v1/bom/can-loveboard_v1_pcb_top.png` - Top-side 3D PCB placement & silkscreen preview (all 170 components rendered).
- `v1/bom/can-loveboard_v1_pcb_bottom.png` - Bottom-side 3D PCB silkscreen & pinout legend preview.
- `v1/bom/can-loveboard_v1.step` - Full 3D board + component STEP assembly for mechanical CAD clearance checks.
- `v1/bom/can-loveboard_jlcpcb_smt_bom.csv` - Full JLCPCB BOM (`63` unique lines / `169` populated parts: `59` SMT + `4` THT lines, `C20` DNP; uncheck the 4 THT lines in JLCPCB UI for Economic SMT-only).
- `v1/bom/can-loveboard_full_bom.csv` - Complete component-by-component reference table.
