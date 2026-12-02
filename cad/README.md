# Mechanical CAD (`can-loveboard v1`)

This folder contains the modified Prusa CORE One L / Nextruder rear printhead cover adapted for the backside (`B.Cu`) through-hole connectors on `can-loveboard v1`.

## Files

- `C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step` - Modified B-Rep STEP solid (exact OpenCASCADE boolean cuts, ready for Fusion / FreeCAD / PrusaSlicer / OrcaSlicer).
- `C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl` - Ready-to-slice high-resolution STL mesh (`0.04 mm` linear deflection).
- `cover_cutout_preview.png` - Top-down rear alignment map showing the modified `1.50 mm` back wall (blue), untouched interior ribs/bosses (red/purple), PCB outline (green), and all 6 `B.Cu` headers (yellow).

![Modified Rear Cover Cutout Alignment](cover_cutout_preview.png)

---

## What Changed vs. Stock `C1L_PRINTHEAD_COVER_REAR_E1_v5.step`

On `can-loveboard v1`, all 8 stock Nextruder Molex SMT connectors and `J7` (`XT30(2+2)`) stay on the inward-facing front side (`F.Cu`), while the 6 extra through-hole headers (`J8`, `JP2`, `J9`, `JP1`, `J10`, `J11`) are mounted on the outward-facing rear side (`B.Cu`) inside the cover's `+8.90 mm`-deep cavity.

Every `B.Cu` header clears all interior ribs and screw bosses of the stock cover with `0` collisions, and all unplugged headers (`JP1`, `JP2`, `J9`, unplugged `J8`) already fit completely inside the unmodified `+8.90 mm` cavity. To allow plugged JST-XH cables (`~9.8 mm` + bend radius) to exit cleanly and give tool-free access to the jumpers, USB flashing header, and SWD port without unscrewing the cover, **3 rounded-rectangle cutouts were made exclusively through the `1.50 mm`-thick outer rear wall** (`Z_cover = -4.50 mm` to `-3.00 mm`):

| Cutout | Backside (`B.Cu`) Headers | Size (`W x H`) | Corner Fillet | PCB Coordinates (`X`, `Y`) | Cover Coordinates (`X`, `Y`) | Purpose |
|---|---|---:|---:|---|---|---|
| **Window 1 (Bottom)** | `J10` (`ENDSTOP`, `B3B-XH-A`) + `J11` (`24V FAN`, `B3B-XH-A`) | `22.9 x 8.3 mm` | `R 1.5 mm` | `X [27.3, 50.2]`, `Y [4.3, 12.6]` | `X [-10.7, +12.2]`, `Y [10.05, 18.35]` | Direct cable entry/exit and latch clearance for permanently connected X-endstop and 24 V aux fan plugs |
| **Window 2 (Top)** | `J8` (`USB`, `B4B-XH-A`) + `JP2` (`BOOT`, `2.54 mm 1x2`) + `J9` (`SWD`, `1.27 mm 1x5`) | `18.5 x 11.6 mm` | `R 1.5 mm` | `X [35.8, 54.3]`, `Y [28.6, 40.2]` | `X [-2.2, +16.3]`, `Y [34.35, 45.95]` | Tool-free access to install the `BOOT` shunt and plug the 4-pin JST-XH USB flashing cable or SWD debugger |
| **Window 3 (Mid-Right)** | `JP1` (`120R` CAN jumper, `2.54 mm 1x2`) | `5.0 x 7.4 mm` | `R 1.2 mm` | `X [21.5, 26.5]`, `Y [10.3, 17.7]` | `X [-16.5, -11.5]`, `Y [16.05, 23.45]` | Removes the thin `2 mm` bar between the two lower stock hex vents directly over `JP1` so the `120 Ω` CAN shunt can be toggled from outside |

### Unchanged Geometry
- All M3 mounting screw holes, counterbores, nut traps, cable-clamp arch, perimeter skirt, and internal ribs are **100% unchanged** from the stock Prusa `C1L_PRINTHEAD_COVER_REAR_E1_v5.step`.
- No thin floating plastic slivers are created where the cutouts meet the stock hexagonal ventilation holes.
- Coordinate transform between PCB (`hardware/v1/can-loveboard.kicad_pcb`) and cover STEP: `X_cover = PCB_X - 38.00 mm`, `Y_cover = PCB_Y + 5.75 mm`, `Z_cover = 5.90 mm - Clear_above_BCu`.

---

## Printing Recommendations

- **Material:** PETG, ASA, or ABS (ASA/ABS strongly recommended for enclosed printers such as the CORE One or Sovol Zero).
- **Orientation:** Outer rear face (`Z_cover = -4.50 mm`) flat on the build plate (same as stock Prusa print orientation; requires no supports for the 3 back-wall cutouts).
- **Settings:** `0.20 mm` layer height, `3` perimeters, `20-25%` gyroid/grid infill.

---

## Attribution

Derived from Prusa Research's official `C1L_PRINTHEAD_COVER_REAR_E1_v5.step` from the [Prusa CORE One L Full CAD Assembly](https://www.printables.com/model/1520379-prusa-core-one-l-full-cad-assembly).
