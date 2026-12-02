# Mechanical CAD (`can-loveboard v1` + Sovol Zero Nextruder Mount)

This folder contains:
1. **2-Piece CNC Aluminum Sovol Zero -> Nextruder Carriage** (uniform **`5.0 mm`** `6061-T6` / `6082-T6` thickness across both parts so both can be machined together from a single `5.0 mm` plate with zero facing, plus 3D-printable fit-test STLs).
2. **Modified Prusa CORE One L / Nextruder Rear Printhead Cover** (`C1L_PRINTHEAD_COVER_REAR_E1_v5`) with precision back-wall cutouts for the `B.Cu` headers on `can-loveboard v1`.

---

## 1. Sovol Zero -> Nextruder 2-Piece CNC Aluminum Carriage (`5.0 mm` `6061-T6` / `6082-T6`)

### Files
- `Sovol_Zero_Nextruder_Mount_P1_FrontPlate.step` / `.stl` - **Part 1:** Main vertical Nextruder, belt-anchor, and X-endstop plate (`72.50 x 48.45 x 5.00 mm`, `31.0 g` in aluminum). Oriented flat on XY (`Z = 0..5 mm`, front face up).
- `Sovol_Zero_Nextruder_Mount_P2_TopBridge.step` / `.stl` - **Part 2:** Top `MGN9H` linear-rail bridge (`43.93 x 24.90 x 5.00 mm`, `13.6 g` in aluminum). Oriented flat on XY (`Z = 0..5 mm`, top counterbore face up).
- `Sovol_Zero_Nextruder_Mount_SinglePlate_5mm_Nested.step` - Both Part 1 and Part 2 nested flat together (`72.50 x 77.35 x 5.00 mm`, `4.00 mm` cutter gap) to machine both parts in one single-plate setup without extra tool changes (fits a `100 x 100 x 5 mm` taped blank or `120 x 100 x 5 mm` clamped blank with a `3.175 mm` endmill).
- `Sovol_Zero_Nextruder_Mount_Assembly.step` - Assembled Part 1 + Part 2 in Sovol Zero world coordinates (`44.6 g` total in aluminum).
- `Sovol_Zero_Nextruder_Mount_FitTest_1Piece.stl` - Fused 1-piece STL for quick 3D-printed fit testing before CNC machining.
- `sovol_mount_preview.png` - Side, front, and top verification overlay against `SOVOL_ZERO_3D.step` and `C1P_Head_assembly_A3_v43.step` (**0 hole-to-hole intersections, 0 3D collisions**, both parked and Y-homed).

![Sovol Zero Nextruder 2-Piece CNC Mount Verification](sovol_mount_preview.png)

### Key Design & Clearance Metrics (Verified via 3D B-Rep Collision Check)
- **Uniform `5.0 mm` `6061-T6` / `6082-T6` Strength & Simplicity:**
  - Stock Sovol Zero `extruder_slide_panel` is `3.0 mm` bent metal, and Prusa's stock `drzak_hlavy_A4_v42` is `6.0 mm` plastic. In **`6061-T6` or `6082-T6`** aluminum (`69-70 GPa` modulus; `6082-T6` is the standard European structural equivalent to `6061-T6` and machines cleanly with crisp `M3` threads; avoid softer `6060-T6` extrusion alloy), `5.0 mm` thickness is `> 20x` stiffer than the stock plastic carriage, weighs only **`44.6 g` combined**, eliminates all thickness-facing operations, and eliminates rear-side flip pockets on both parts.
- **Nozzle Position vs. Stock Sovol Zero:**
  - Front-to-back overhang (`Z_front`): `384.82 mm` vs. stock `387.64 mm` (**`2.82 mm` LESS overhang** than stock Sovol Zero, preserving full Y travel and front door clearance at `Y_max`).
  - Vertical nozzle height (`Y_up`): `146.00 mm` vs. stock `130.00 mm` (`+16.0 mm` higher, so `C1L_PRINTHEAD_COVER_REAR`, `CXL_Loveboard_mount`, and the extruder motor all sit cleanly above `MGN9H` and `Part 2`, while the top PTFE fitting at `277.65 mm` stays lower than Sovol's stock motor at `280.26 mm`).
  - Horizontal center (`X`): `30.50 mm` (places the right Nextruder standoff holes at `X = 58.50 mm`, keeping solid aluminum walls clear of the `5.5 mm`-deep right belt-clamp M3 threads with **zero cross-hole interference**).
- **Zero Rear Y-Homing Collisions:**
  - At `Y_homed` (X-beam rear touching the Sovol Zero Y-limit switch at `Z = 231.36 mm`), `can-loveboard` + modified rear cover sit cleanly above Sovol's `back middle profile` (`Y_up = 151..166 mm`) and `+36 mm` in front of `back top profile` (`Z = 189.9 mm`).
- **Stock Sovol Zero Hardware Reused Unchanged:**
  - **2x Stock Belt Clamp Blocks (`JXHSV05P-06025-d`):** Bolt directly to the left (`X = 23.52`) and right (`X = 67.45`) `5.0 mm` side faces of Part 1 (`2x M3` tapped holes per side, `5.5 mm` deep, centered dead-middle at `Z = 365.32`, `Y_up = 175.70 / 197.70`), keeping factory CoreXY belt planes and tension untouched.
  - **Stock X-Limit Switch (`JXHMP4602-12019-g`):** Bolts flat against the rear face of Part 1's lower-left ear (`2x Ø2.50 mm` holes, `9.50 mm` vertical spacing at `(22.55, 152.90)` and `(22.58, 143.40)`), triggering the factory `X = 0` plane with a short wire run to `J10` (`ENDSTOP`) on `can-loveboard`.

---

### Part Cooling (MK4S 360-Degree High-Flow Cooling)

> **Why not the stock Prusa CORE One rear `5020` blower?**
> On the CORE One, `C1L PRINT FAN SHROUD A10 v8` and the rear `LDO50x20` blower extend `69 mm` behind `drzak_hlavy`. On the Sovol Zero, that rear blower collides **`49.2 mm`** into Sovol's fixed `back middle profile` (`Z = 228.9 mm`, `Y_up = 151..166 mm`) and **`10.2 mm`** into `back top profile` (`Z = 189.9 mm`) before the X-beam can trigger the Y-limit switch.

This setup keeps 100% of the Nextruder core + `CXL_Loveboard_mount` + `can-loveboard` + modified rear cover, paired with **Prusa's MK4S 360-degree high-flow front cooling fan (`5 V` 3-pin `5020` turbine)**, which mounts to the front/bottom of the Nextruder heatsink (zero rear protrusion, full `152 x 152 mm` Y travel, plugs directly into `J5` `P-FAN` on `can-loveboard`).

#### Parts to Print for MK4S 360-Degree Cooling
Download from [Prusa MK4S/MK3.9S Printable Parts (Printables #451500)](https://www.printables.com/model/451500-mk4smk39s-printable-parts/files):
- **MK4S high-flow `fan-shroud`** (`fan-shroud-mk4s`, **must be printed in PCCF, ASA, or ABS** due to nozzle proximity).
- **MK4S front print-fan holder / `fan-door-cover`** (PETG, ASA, or PCCF) that mounts the `5 V` MK4S high-flow blower to the Nextruder heatsink.

*(Printables #451500 contains the full MK4S extruder folder; only the print-fan shroud and front fan holder/door parts are needed when keeping the stock Nextruder core and `CXL_Loveboard_mount`.)*

---

### Hardware List (Carriage Assembly)
- **Part 1 <-> Part 2 joint:** `4x M3x10` low-profile SHCS (`DIN 7984`, `2.0 mm` head) or `ISO 7380` button-head screws (recessed flush in `Ø5.80 x 2.00 mm` counterbores, leaving `3.00 mm` aluminum web).
- **Part 2 -> `MGN9H` rail block:** `4x M3x6` or `M3x8` low-profile SHCS (`DIN 7984`) or `ISO 7380` button-head screws (recessed flush in `Ø5.80 x 2.00 mm` counterbores, leaving `3.00 mm` aluminum web).
- **Stock Sovol Zero parts reused:** `2x` belt clamp blocks (`JXHSV05P-06025-d`) + `4x M3x12` SHCS, `1x` X-limit switch (`JXHMP4602-12019-g`) + mounting screws (`M3` tapped or `M2.5` + nut).
- **Stock Prusa Nextruder parts reused:** `3x` `Sloupek M3x12` stainless hex standoffs (`4.5 mm` male M3 thread sits flush inside the `5.0 mm` plate) + `3x M3x10` heatsink screws, `2x M3x10` screws for `CXL_Loveboard_mount_A4_v11`, plus the MK4S high-flow fan & shroud fasteners.

---

### 3D-Printed Fit Test (Before CNC Machining)
Before machining aluminum, print either:
- **`Sovol_Zero_Nextruder_Mount_FitTest_1Piece.stl`** (single fused part for the fastest verification of `MGN9H` holes, belt alignment, X-limit switch triggering, Nextruder standoffs, rear cover clearance, and Y-homing clearance), **OR**
- **`Sovol_Zero_Nextruder_Mount_P1_FrontPlate.stl` + `Sovol_Zero_Nextruder_Mount_P2_TopBridge.stl`** separately to verify the 2-piece bolted joint as well.
- Suggested test-print settings: PLA or PETG, `0.20 mm` layer height, `3` perimeters, `20%` infill.

---

### CNC Machining Notes (`5.0 mm` `6061-T6` / `6082-T6` Aluminum Plate)

Both Part 1 and Part 2 use exact **`5.00 mm`** stock thickness (no facing and no rear flip pockets). Recommended alloys are **`6061-T6`** or **`6082-T6`** (avoid softer `6060-T6`, which tends to gum up small single-flute bits and yields weaker `M3` threads). All internal corner radii are `>= 2.0 mm`, compatible with `2.0 mm` or `3.175 mm` (`1/8"`) single-flute aluminum endmills, `2.5 mm` drill bits, and `M3` thread mills or hand taps.

1. **Op 1 (Single flat setup on a `5.0 mm` `6061-T6` / `6082-T6` plate, machining both parts together via `Sovol_Zero_Nextruder_Mount_SinglePlate_5mm_Nested.step` or individually):**
   - Drill `Ø2.50 mm` through holes on Part 1 (`3x` Nextruder standoffs, `2x` LoveBoard mount, `2x` X-limit switch) and thread-mill or tap `M3`.
   - Bore `Ø3.40 mm` through holes + `Ø5.80 x 2.00 mm` deep low-profile counterbores on Part 1 (`4x` joint screws) and Part 2 (`4x` `MGN9H` screws).
   - Profile outer contours of Part 1 (`72.50 x 48.45 mm`) and Part 2 (`43.93 x 24.90 mm`). In the nested STEP layout (`72.50 x 77.35 x 5.00 mm`), spacing between parts is `4.00 mm` (clears a `3.175 mm` endmill; fits a `100 x 100 x 5 mm` taped blank or `120 x 100 x 5 mm` clamped blank).
2. **Op 2 (Simple edge drill & tap in a vice; all edge holes sit dead-center at `2.50 mm` from each face):**
   - **Part 1 left & right `5.0 mm` edges:** `2x Ø2.50 mm x 5.5 mm` deep per side (`22.00 mm` apart, `Y_up = 175.70 / 197.70`), thread-mill or tap `M3` for the stock Sovol Zero belt blocks.
   - **Part 2 front `5.0 mm` edge:** `4x Ø2.50 mm x 6.0 mm` deep (`8.48, 18.68, 25.28, 34.98 mm` from the left edge), thread-mill or tap `M3` for the 4 joint screws.

---

## 2. Modified Prusa CORE One L Rear Printhead Cover

### Files
- `C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step` - Modified B-Rep STEP solid (exact OpenCASCADE boolean cuts).
- `C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl` - Ready-to-slice high-resolution STL mesh (`0.04 mm` linear deflection).
- `cover_cutout_preview.png` - Top-down rear alignment map showing the modified `1.50 mm` back wall (blue), untouched interior ribs/bosses (red/purple), PCB outline (green), and all 6 `B.Cu` headers (yellow).

![Modified Rear Cover Cutout Alignment](cover_cutout_preview.png)

### What Changed vs. Stock `C1L_PRINTHEAD_COVER_REAR_E1_v5.step`

On `can-loveboard v1`, all 8 stock Nextruder Molex SMT connectors and `J7` (`XT30(2+2)`) stay on the inward-facing front side (`F.Cu`), while the 6 extra through-hole headers (`J8`, `JP2`, `J9`, `JP1`, `J10`, `J11`) are mounted on the outward-facing rear side (`B.Cu`) inside the cover's `+8.90 mm`-deep cavity.

Every `B.Cu` header clears all interior ribs and screw bosses of the stock cover with `0` collisions, and all unplugged headers (`JP1`, `JP2`, `J9`, unplugged `J8`) already fit completely inside the unmodified `+8.90 mm` cavity. To allow plugged JST-XH cables (`~9.8 mm` + bend radius) to exit cleanly and provide tool-free access to jumpers, USB flashing, and SWD without unscrewing the cover, **3 rounded-rectangle cutouts were cut exclusively through the `1.50 mm`-thick outer rear wall** (`Z_cover = -4.50 mm` to `-3.00 mm`):

| Cutout | Backside (`B.Cu`) Headers | Size (`W x H`) | Corner Fillet | PCB Coordinates (`X`, `Y`) | Cover Coordinates (`X`, `Y`) | Purpose |
|---|---|---:|---:|---|---|---|
| **Window 1 (Bottom)** | `J10` (`ENDSTOP`, `B3B-XH-A`) + `J11` (`24V FAN`, `B3B-XH-A`) | `22.9 x 8.3 mm` | `R 1.5 mm` | `X [27.3, 50.2]`, `Y [4.3, 12.6]` | `X [-10.7, +12.2]`, `Y [10.05, 18.35]` | Direct cable entry/exit and latch clearance for permanently connected X-endstop and 24 V aux fan plugs |
| **Window 2 (Top)** | `J8` (`USB`, `B4B-XH-A`) + `JP2` (`BOOT`, `2.54 mm 1x2`) + `J9` (`SWD`, `1.27 mm 1x5`) | `18.5 x 11.6 mm` | `R 1.5 mm` | `X [35.8, 54.3]`, `Y [28.6, 40.2]` | `X [-2.2, +16.3]`, `Y [34.35, 45.95]` | Tool-free access to install the `BOOT` shunt and plug the 4-pin JST-XH USB flashing cable or SWD debugger |
| **Window 3 (Mid-Right)** | `JP1` (`120R` CAN jumper, `2.54 mm 1x2`) | `5.0 x 7.4 mm` | `R 1.2 mm` | `X [21.5, 26.5]`, `Y [10.3, 17.7]` | `X [-16.5, -11.5]`, `Y [16.05, 23.45]` | Removes the thin `2 mm` bar between the two lower stock hex vents directly over `JP1` so the `120 Ω` CAN shunt can be toggled from outside |

- **Unchanged Geometry:** All M3 mounting screw holes, counterbores, nut traps, cable-clamp arch, perimeter skirt, and internal ribs are 100% unchanged from the stock Prusa `C1L_PRINTHEAD_COVER_REAR_E1_v5.step`.
- **Printing Recommendations:** PETG, ASA, or ABS (ASA/ABS recommended for enclosed printers), outer rear face (`Z_cover = -4.50 mm`) flat on the build plate, `0.20 mm` layers, `3` perimeters, `20-25%` infill, no supports required for the 3 cutouts.

---

## Attribution

- Rear cover derived from Prusa Research's official `C1L_PRINTHEAD_COVER_REAR_E1_v5.step` ([Prusa CORE One L Full CAD Assembly](https://www.printables.com/model/1520379-prusa-core-one-l-full-cad-assembly)).
- Front part-cooling duct references Prusa Research's official [MK4S/MK3.9S Printable Parts (#451500)](https://www.printables.com/model/451500-mk4smk39s-printable-parts/files).
- Sovol Zero carriage geometry verified against Sovol's official `SOVOL_ZERO_3D.step` assembly.
