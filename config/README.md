# Firmware & Klipper / Kalico Configuration (`can-loveboard v1`)

This folder contains the firmware build instructions (`make menuconfig`) for **Katapult** and **Klipper / Kalico**, plus a netlist-verified sample toolhead configuration in [toolhead.cfg](toolhead.cfg).

---

## 1. Hardware Summary (Firmware-Relevant)

| Peripheral | Pin(s) | Notes |
|---|---|---|
| MCU | `STM32G0B1CCU7` | `256 KiB` Flash, `144 KiB` RAM, `64 MHz` |
| HSE Crystal | `PF0` / `PF1` | **`12 MHz`** external crystal (`Y1`) |
| CAN Bus (`FDCAN2`) | `PB0` (`CAN_RX`), `PB1` (`CAN_TX`) | `TJA1051TK/3/1J`, optional `120 Ω` shunt on `JP1` |
| USB FS (DFU / Bench) | `PA11` (`USB_DM`), `PA12` (`USB_DP`) | Keyed 4-pin JST-XH (`J8` on `B.Cu`: `1:5V, 2:D-, 3:D+, 4:GND`) |
| Bootloader Select | `PA14-BOOT0` (shared with `SWCLK`) | `10 kΩ` pull-down + `2.54 mm` jumper `JP2` (`BOOT` on `B.Cu`, `1 kΩ` series `R53` to `+3V3`). Requires option bit `nBOOT_SEL = 0` for the pin to be honoured; a blank chip enters the ROM bootloader regardless |
| Status LED | `PC13` | White LED (`D6`), **active HIGH** |
| SWD Recovery | `PA13`, `PA14`, `PF2` (`NRST`) | `1.27 mm 1x5` header `J9` on `B.Cu` (`1:3V3, 2:DIO, 3:CLK, 4:RST, 5:GND`) |

---

## 2. Step 1: Build & Flash Katapult Bootloader

Clone Katapult on the printer host (Raspberry Pi / CB1 / etc.):

```bash
cd ~
git clone https://github.com/Arksine/katapult
cd ~/katapult
make menuconfig
```

### Katapult `make menuconfig` Settings

Select these exact options:

- **Micro-controller Architecture:** `STMicroelectronics STM32`
- **Processor model:** `STM32G0B1`
- **Build Katapult deployment application:** `Do not build`
- **Clock Reference:** `12 MHz crystal`
- **Communication interface:** `CAN bus (on PB0/PB1)`
- **Application start offset:** `8KiB offset`
- **CAN bus speed:** `1000000` *(must match the host `can0` bitrate, e.g. `1000000` or `500000`)*
- **Support bootloader entry on rapid double click of reset button:** `[ ]` *(unchecked; this board uses `JP2` or CAN bootloader entry)*
- **Enable bootloader entry on button (or gpio) state:** `[ ]` *(unchecked)*
- **Enable Status LED:** `[*]`
  - **Status LED GPIO Pin:** `PC13`

Build Katapult:

```bash
make clean
make -j4
```

### Flash Katapult via USB DFU (`J8` + `JP2`)

`24 V` power is **not** required on the bench. Supplying `5 V` via `J8` powers the `3.3 V` LDO safely through the on-board Schottky diode-OR (`D5`).

1. Disconnect the `24 V` `XT30(2+2)` umbilical (`J7`).
2. Install a `2.54 mm` jumper shunt on **`JP2` (`BOOT`)** on the back (`B.Cu`) of the board.
3. Plug a 4-pin JST-XH (`XHP-4`) USB flashing cable into **`J8` (`1:5V, 2:D-, 3:D+, 4:GND`)** and connect it to the host PC / Pi.
4. Confirm STM32 ROM DFU mode appears:
   ```bash
   lsusb
   # Expect: 0483:df11 STMicroelectronics STM Device in DFU Mode
   ```
5. Flash Katapult to `0x08000000`:
   ```bash
   sudo dfu-util -a 0 -D ~/katapult/out/katapult.bin --dfuse-address 0x08000000:force:mass-erase -d 0483:df11
   ```
6. Unplug USB from `J8` and **remove the `JP2` (`BOOT`) shunt**.
7. Connect the `24 V` + CAN umbilical to `J7` (install the **`JP1` (`120R`)** shunt if the toolhead is at the end of the CAN bus). The white status LED (`D6`) should blink rapidly, confirming Katapult is running.
8. Query the board's CAN UUID:
   ```bash
   python3 ~/katapult/scripts/flashtool.py -i can0 -q
   ```
   Save the reported `canbus_uuid` (e.g. `a1b2c3d4e5f6`).

---

## 3. Step 2: Build & Flash Klipper / Kalico

```bash
cd ~/klipper
make menuconfig
```

### Klipper / Kalico `make menuconfig` Settings (CAN Bus Mode)

- **Enable extra low-level configuration options:** `[*]`
- **Micro-controller Architecture:** `STMicroelectronics STM32`
- **Processor model:** `STM32G0B1`
- **Bootloader offset:** `8KiB bootloader` *(matches Katapult)*
- **Clock Reference:** `12 MHz crystal`
- **Communication interface:** `CAN bus (on PB0/PB1)`
- **CAN bus speed:** `1000000` *(must match Katapult and the host `can0` interface)*
- **GPIO pins to set at micro-controller startup:** *(leave blank; hardware pull-down `R51` keeps heater MOSFET `Q2` off during reset)*

*(Note: For USB-only bench testing without CAN, switch **Communication interface** to `USB (on PA11/PA12)` and leave **Bootloader offset** at `8KiB bootloader` or `No bootloader` if flashing directly over DFU.)*

Build and flash over CAN via Katapult:

```bash
make clean
make -j4
python3 ~/katapult/scripts/flashtool.py -i can0 -u <CANBUS_UUID> -f ~/klipper/out/klipper.bin
```

For future firmware updates after Klipper is already running, `flashtool.py` automatically requests Katapult bootloader entry over CAN without touching any jumper.

---

## 4. Step 3: Add `toolhead.cfg` to the Printer Config

1. Copy [toolhead.cfg](toolhead.cfg) into the Klipper `printer_data/config/` directory.
2. Replace `REPLACE_WITH_CANBUS_UUID` with the UUID from Step 1.
3. Include it from the main `printer.cfg`:
   ```ini
   [include toolhead.cfg]
   ```
4. Verify before heating or homing:
   - Confirm `extruder`, `nextruder_heatbreak`, and `can_loveboard_pcb` read room temperature (`~20-25 C`).
   - Run `DUMP_TMC STEPPER=extruder` to verify single-wire UART on `PA15`.
   - Test both `5 V` fans (`J5` print fan, `J6` hotend fan) and verify tachometer RPM readouts.
   - Check filament sensor polarity with `QUERY_FILAMENT_SENSOR SENSOR=nextruder_filament` (invert `switch_pin` with `!` if needed for the installed magnet polarity).
   - Run `PID_CALIBRATE HEATER=extruder TARGET=215` and calibrate extruder `rotation_distance`.
   - If using the `CS1237` load cell (`PB6`/`PB7`), calibrate per Klipper/Kalico's `[load_cell]` documentation before probing the bed.
