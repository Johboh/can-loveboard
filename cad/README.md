# Mechanical CAD (`can-loveboard v1` + Sovol Zero Nextruder Mount)

This folder contains:
1. **2-Piece CNC Aluminum Sovol Zero -> Nextruder Carriage** in **two uniform plate thicknesses**:
   - [`sovol_zero_mount_5mm/`](sovol_zero_mount_5mm/) - Lightweight **`5.0 mm`** variant (`44.6 g` total, zero rear flip pockets).
   - [`sovol_zero_mount_8mm/`](sovol_zero_mount_8mm/) - Heavy-duty **`8.0 mm`** variant (`70.6 g` total, standard `ISO 4762` `M3` SHCS counterbores, `2.5 mm` walls around every side-edge thread).
2. **Full 3D Assembly Example ([`assembly_example/`](assembly_example/))** - Colored hierarchical AP214 STEP showing the Nextruder + `8.0 mm` CNC mount + `can-loveboard v1` PCB + modified rear cover + MK4S front cooling fitted inside the Sovol Zero gantry and frame.
3. **Modified Prusa CORE One L / Nextruder Rear Printhead Cover** (`C1L_PRINTHEAD_COVER_REAR_E1_v5`) with precision back-wall cutouts for the `B.Cu` headers on `can-loveboard v1`.

---

## 1. Sovol Zero -> Nextruder 2-Piece CNC Aluminum Carriage (`5.0 mm` & `8.0 mm`)

### Variant Comparison (`6061-T6` / `6082-T6` Aluminum)

| Feature | `5.0 mm` Variant (`sovol_zero_mount_5mm/`) | `8.0 mm` Variant (`sovol_zero_mount_8mm/`) |
|---|---|---|
| **Part 1 (`FrontPlate`)** | `72.50 x 48.45 x 5.00 mm` (`31.0 g`) | `75.50 x 48.45 x 8.00 mm` (`50.1 g`) |
| **Part 2 (`TopBridge`)** | `43.93 x 24.90 x 5.00 mm` (`13.6 g`) | `43.93 x 23.40 x 8.00 mm` (`20.5 g`) |
| **Combined Aluminum Mass** | **`44.6 g`** (lowest inertia) | **`70.6 g`** (highest thread/joint margin) |
| **Single-Plate Nested Size (`4.0 mm` gap)** | `72.50 x 77.35 x 5.00 mm` | `75.50 x 75.85 x 8.00 mm` |
| **Nozzle `Z_front` vs. Stock Sovol Zero (`387.64 mm`)** | `384.82 mm` (`-2.82 mm` less overhang) | `386.32 mm` (`-1.32 mm` less overhang) |
| **Nozzle `Y_up` vs. Stock Sovol Zero (`130.00 mm`)** | `146.00 mm` (`+16.0 mm`) | `149.00 mm` (`+19.0 mm`) |
| **Counterbore Fasteners (Joint & `MGN9H`)** | Low-profile `M3` (`DIN 7984` / `ISO 7380`, `Ø5.8 x 2.0 mm` c'bore, `3.0 mm` web) | Standard `M3` SHCS (`ISO 4762`, `Ø6.0 x 3.2 mm` c'bore, `4.8 mm` web) |
| **Wall Around `M3` Side-Edge Threads** | `1.00 mm` per side (tighter; thread-mill or tap carefully) | **`2.50 mm` per side** (very forgiving to drill & tap) |
| **Rear Flip Pocket on Part 1** | **None** (zero rear flip required) | 2 shallow rear relief steps (`2.0 mm` top LoveBoard clearance + `0.73 mm` X-switch ear clearance) |
| **3D Audit (`SOVOL_ZERO_3D` + `C1P_Head`)** | `0` hole clashes, `0` 3D collisions | `0` hole clashes, `0` 3D collisions |

### Files in Each Variant Subfolder (`sovol_zero_mount_5mm/` & `sovol_zero_mount_8mm/`)
- `*_P1_FrontPlate.step` / `.stl` - Part 1 oriented flat on XY (front face up).
- `*_P2_TopBridge.step` / `.stl` - Part 2 oriented flat on XY (top `MGN9H` counterbore face up).
- `*_SinglePlate_Nested.step` - Both Part 1 and Part 2 nested flat together (`4.00 mm` gap) for single-plate machining in one setup.
- `*_Assembly.step` - Assembled Part 1 + Part 2 in Sovol Zero world coordinates.
- `*_FitTest_1Piece.stl` - Fused 1-piece STL for quick 3D-printed fit testing before machining aluminum.
- `sovol_mount_*_preview.png` - Side, front, and top verification overlay against `SOVOL_ZERO_3D.step` and `C1P_Head_assembly_A3_v43.step`.

| `5.0 mm` Variant Verification | `8.0 mm` Variant Verification |
| :---: | :---: |
| ![5mm Mount Verification](sovol_zero_mount_5mm/sovol_mount_5mm_preview.png) | ![8mm Mount Verification](sovol_zero_mount_8mm/sovol_mount_8mm_preview.png) |

---

### Recommended Aluminum Alloy & Ideal Stock Size (`10 mm` Increments)

- **Recommended Alloys:** **`6061-T6`** or **`6082-T6`** (`6082-T6` is the standard European structural equivalent to `6061-T6`, breaks chips cleanly, and holds crisp `M3` threads). Avoid softer architectural `6060-T6`, which tends to gum up small single-flute bits and strips `M3` threads more easily.
- **Best Stock Sizes (when picking freely in `10 mm` steps, to machine BOTH Part 1 and Part 2 together on one plate with a `3.175 mm` / `1/8"` endmill):**
  - **Superglue + painter's tape workholding:** **`100 x 100 x 5 mm`** (or **`100 x 100 x 8 mm`**) - gives `~11-14 mm` perimeter margin on all four sides around the `~75 x 77 mm` nested layout with minimal material waste.
  - **Toe/step clamp workholding (recommended universal blank size):** **`120 x 100 x 5 mm`** (or **`120 x 100 x 8 mm`**) - gives `~22-24 mm` clamping zones on the left and right edges plus `~11-12 mm` top/bottom margin (also cuts cleanly from standard `100 mm`-wide flat bar stock).

---

### Key Design & Clearance Notes
- **Zero Rear Y-Homing Collisions:** At `Y_homed` (X-beam rear touching the Sovol Zero Y-limit switch at `Z = 231.36 mm`), `can-loveboard` + modified rear cover sit cleanly above Sovol's `back middle profile` (`Y_up = 151..166 mm`) and `+36 mm` in front of `back top profile` (`Z = 189.9 mm`).
- **Stock Sovol Zero Hardware Reused Unchanged:**
  - **2x Stock Belt Clamp Blocks (`JXHSV05P-06025-d`):** Bolt directly to the left (`X = 23.52`) and right (`X = 67.45`) side faces of Part 1 (`2x M3` tapped holes per side, `5.5 mm` deep, centered dead-middle on the plate thickness at `Z = 365.32`, `Y_up = 175.70 / 197.70`), keeping factory CoreXY belt planes and tension untouched.
  - **Stock X-Limit Switch (`JXHMP4602-12019-g`):** Bolts to the rear of Part 1's lower-left ear (`2x Ø2.50 mm` holes, `9.50 mm` vertical spacing at `(22.55, 152.90)` and `(22.58, 143.40)`), triggering the factory `X = 0` plane with a short wire run to `J10` (`ENDSTOP`) on `can-loveboard`.

---

### Part Cooling (MK4S 360-Degree High-Flow Cooling)

> **Why not the stock Prusa CORE One rear `5020` blower?**
> On the CORE One, `C1L PRINT FAN SHROUD A10 v8` and the rear `LDO50x20` blower extend `69 mm` behind `drzak_hlavy`. On the Sovol Zero, that rear blower collides **`49.2 mm`** into Sovol's fixed `back middle profile` (`Z = 228.9 mm`, `Y_up = 151..166 mm`) and **`10.2 mm`** into `back top profile` (`Z = 189.9 mm`) before the X-beam can trigger the Y-limit switch.

This setup keeps 100% of the Nextruder core + `CXL_Loveboard_mount` + `can-loveboard` + modified rear cover, paired with **Prusa's MK4S 360-degree high-flow front cooling fan (`5 V` 3-pin `5020` turbine)**, which mounts to the front/bottom of the Nextruder heatsink (zero rear protrusion, full `152 x 152 mm` Y travel, plugs directly into `J5` `P-FAN` on `can-loveboard`).

#### Parts to Print for MK4S 360-Degree Cooling
Download from [Prusa MK4S/MK3.9S Printable Parts (Printables #451500)](https://www.printables.com/model/451500-mk4smk39s-printable-parts/files):
- **MK4S high-flow `fan-shroud`** (`fan-shroud-mk4s`, **must be printed in PCCF, ASA, or ABS** due to nozzle proximity).
- **MK4S front print-fan holder / `fan-door-cover`** (PETG, ASA, or PCCF) that mounts the `5 V` MK4S high-flow blower to the Nextruder heatsink.

---

### Hardware List (Carriage Assembly)
- **Part 1 <-> Part 2 joint:**
  - `5.0 mm` variant: `4x M3x10` low-profile SHCS (`DIN 7984`) or `ISO 7380` button-head screws.
  - `8.0 mm` variant: `4x M3x10` or `M3x12` standard SHCS (`ISO 4762`).
- **Part 2 -> `MGN9H` rail block:**
  - `5.0 mm` variant: `4x M3x6` or `M3x8` low-profile SHCS (`DIN 7984`) or `ISO 7380` button-head screws.
  - `8.0 mm` variant: `4x M3x10` standard SHCS (`ISO 4762`).
- **Stock Sovol Zero parts reused:** `2x` belt clamp blocks (`JXHSV05P-06025-d`) + `4x M3x12` SHCS, `1x` X-limit switch (`JXHMP4602-12019-g`) + mounting screws (`M3` tapped or `M2.5` + nut).
- **Stock Prusa Nextruder parts reused:** `3x` `Sloupek M3x12` stainless hex standoffs + `3x M3x10` heatsink screws, `2x M3x10` screws for `CXL_Loveboard_mount_A4_v11`, plus the MK4S high-flow fan & shroud fasteners.

---

### 3D-Printed Fit Test (Before CNC Machining)
Before machining aluminum, print either:
- **`*_FitTest_1Piece.stl`** (single fused part for the fastest verification of `MGN9H` holes, belt alignment, X-limit switch triggering, Nextruder standoffs, rear cover clearance, and Y-homing clearance), **OR**
- **`*_P1_FrontPlate.stl` + `*_P2_TopBridge.stl`** separately to verify the 2-piece bolted joint as well.
- Suggested test-print settings: PLA or PETG, `0.20 mm` layer height, `3` perimeters, `20%` infill.

---

### Step-by-Step CNC Operation Sequence

Every internal corner radius is `>= 2.0 mm` and all holes use a single unified `M3` fastener size (`Ø2.50 mm` tap pilot / `Ø3.40 mm` clearance / `Ø5.8-6.0 mm` counterbore).

1. **Op 1 - Primary Flat Face (Both Part 1 & Part 2 together on one plate using `*_SinglePlate_Nested.step`):**
   - Clamp or tape a `100 x 100` or `120 x 100 mm` plate (`5.0 mm` or `8.0 mm` thick) flat on the spoilboard/fixture plate with zero thickness facing needed.
   - Drill/bore all `Ø2.50 mm` through holes on Part 1 (`3x` Nextruder standoffs, `2x` LoveBoard mount, `2x` X-limit switch) and thread-mill (or hand-tap later) `M3`.
   - Bore all `Ø3.40 mm` through holes and counterbores on Part 1 (`4x` joint holes) and Part 2 (`4x` `MGN9H` holes).
   - Chamfer top hole edges (`0.2-0.3 mm`), then run the outer 2D contour cutouts for both Part 1 and Part 2 (use holding tabs or bolt through the cleared holes into a sacrificial fixture).
2. **Op 2 - Part 1 Rear Relief Steps (`8.0 mm` variant ONLY; skip completely on `5.0 mm` variant):**
   - Flip Part 1 `180°` (rear face up) in a vice or soft jaws and probe the corner.
   - Mill the `2.00 mm` deep LoveBoard clearance step across the top rear (`Y_up >= 206.25 mm`, leaving `6.00 mm` wall) and the `0.73 mm` deep X-switch relief step on the lower-left ear (`Y_up <= 160.00 mm`).
3. **Op 3 - Part 1 Left Side Edge (Belt Clamp Holes):**
   - Stand Part 1 vertically in a vice with the **left `44 mm`-span side edge** (`X = 23.52`) facing up, leveled on parallels.
   - Probe the exact thickness centerline (`2.50 mm` from each face on `5 mm` plate, `4.00 mm` on `8 mm` plate).
   - Drill `2x Ø2.50 mm x 5.5 mm` deep (`22.00 mm` apart), chamfer, and thread-mill or hand-tap `M3`.
4. **Op 4 - Part 1 Right Side Edge (Rotate `180°` in Vice):**
   - Rotate Part 1 `180°` so the **right side edge** (`X = 67.45`) faces up on parallels.
   - Probe centerline and drill `2x Ø2.50 mm x 5.5 mm` deep (`22.00 mm` apart), chamfer, and thread-mill or hand-tap `M3`.
5. **Op 5 - Part 2 Front Mating Edge (Rotate Edge Up in Vice):**
   - Stand Part 2 vertically in a vice with the **front `43.93 mm` mating edge** facing up (the edge closer to the `MGN9H` front holes).
   - Probe the thickness centerline (`2.50 mm` on `5 mm` plate, `4.00 mm` on `8 mm` plate).
   - Drill `4x Ø2.50 mm x 6.0 mm` deep (`8.48, 18.68, 25.28, 34.98 mm` from the left edge), chamfer, and thread-mill or hand-tap `M3`.

---

### Makera CNC Section (Carvera / Carvera Air / Z1) - Recommended Operations & Endmills

All Makera desktop CNC machines share the same `1/8"` (`3.175 mm`) collet ecosystem and standard metal bit kit. The operations below are tailored directly to Makera's standard aluminum tooling on `6061-T6` / `6082-T6`:

| Operation | Recommended Makera Bit | Practical Strategy Notes (`6061-T6` / `6082-T6`) |
|---|---|---|
| **Outer Contours & `8 mm` Rear Steps** | **Single-Flute 'O' Metal Bit `3.175 x 12 mm`** | Use adaptive / helical entry (`2°` ramp), shallow axial DOC (`0.20-0.30 mm`), `25-35%` stepover (`~0.8-1.1 mm`), and a light `0.10 mm` radial spring finishing pass. Leave `3-4` tabs (`0.8 mm` tall) on Op 1 cutouts. |
| **Tight Counterbores (`Ø5.8-6.0 mm`) & `Ø3.4 mm` Holes** | **Single-Flute 'O' Metal Bit `2.0 x 8 mm`** | Helical bore `Ø3.40 mm` holes (`0.15-0.20 mm` pitch per rev) and circular-pocket counterbores (`Ø5.80 x 2.00 mm` for `5 mm` or `Ø6.00 x 3.20 mm` for `8 mm`) with a light spring finish pass for crisp screw seating. |
| **`M3` Tap Pilot Holes (`Ø2.50 mm`)** | **TiN Coating Drill Bit `2.5 mm`** *(or helical bore w/ `2.0 x 8 mm`)* | Peck drill (`0.5-1.0 mm` peck depth, full retract) to evacuate aluminum chips cleanly, especially on blind `5.5-6.0 mm` side-edge holes in Ops 3-5. |
| **`M3` Internal Threads** | **Thread Milling Bit `M3 (d2.4 mm) x 9 mm`** *(or manual `M3x0.5` tap)* | Climb-mill from bottom up in `2-3` radial passes (`0.50 mm` pitch) for smooth, zero-breakage `M3` threads in aluminum. Alternatively, hand-tap after Op 5 using cutting oil/WD-40 (`1/2` turn in, `1/4` turn back). |
| **Edge Deburring & Hole Lead-In** | **Chamfering Bit `90°`** | Run a `0.25-0.30 mm` chamfer pass on all top contours and drilled holes before thread milling so screws start cleanly and edges are safe to handle. |

**General Makera Aluminum Tips:**
- **Chip evacuation:** Keep air assist/vacuum running and apply a light mist/spritz of IPA or WD-40 during slotting and blind drilling to prevent Built-Up Edge (BUE) on single-flute cutters.
- **Workholding for Ops 3-5:** Use a low-profile precision vice with step parallels so the `5.0 mm` / `8.0 mm` edge sits dead-level and protrudes only `~2-3 mm` above the jaws for maximum rigidity.

---

## 2. Full 3D Assembly Example ([`assembly_example/`](assembly_example/))

### Files
- [`assembly_example/Sovol_Zero_Nextruder_Assembly_Example.step`](assembly_example/Sovol_Zero_Nextruder_Assembly_Example.step) - Instanced, colored AP214 STEP assembly (`~41.5 MB`) organized into 6 named sub-assemblies:
  1. `01_Sovol_Zero_Frame_And_Gantry` - Sovol Zero frame, motors, Y-rails, X-beam, `MGN9H` block, reused stock belt clamp blocks + `M3x12` screws, and reused stock X-limit switch (stock Sovol extruder removed).
  2. `02_Sovol_Zero_Nextruder_Mount_8mm` - 2-piece `8.0 mm` CNC aluminum carriage (`Part 1` + `Part 2`).
  3. `03_Prusa_Nextruder_Core` - Prusa Nextruder heatsink, planetary gearbox, extruder motor, heatsink fan, `3x Sloupek M3x12` standoffs, and `CXL Loveboard mount A4 v11`.
  4. `04_can_loveboard_v1_PCB` - Full 3D `can-loveboard v1` KiCad PCB seated on the LoveBoard mount (`0` interference with the modified rear cover; all 6 `B.Cu` headers aligned behind the 3 rear cutouts).
  5. `05_C1L_Rear_Cover_Modified_can_loveboard` - Modified rear printhead cover with the 3 back-wall cutouts.
  6. `06_MK4S_Front_Cooling_And_Nozzle` - Nextruder nozzle, `fan-shroud-mk4s_r1`, `fan-door-cover_r1`, `fan-case-r2`, `fan-case-cover_r1`, fan-door bracket, and `5020` turbine blower.
- [`assembly_example/assembly_example_preview.png`](assembly_example/assembly_example_preview.png) - Full side, front, and zoomed toolhead verification views.

![Sovol Zero Nextruder Full Assembly Example](assembly_example/assembly_example_preview.png)

> **Front-Door Clearance Note (MK4S Front Blower):**
> In the parked X-beam position (`Z_rail = 347.92 mm`, `109.1 mm` forward of `Y_homed`), the angled MK4S front `fan-case-r2` reaches `Z_front = 465.9 mm` (`5.5 mm` behind Sovol Zero's front door seal strip at `Z = 471.4 mm`). With the front door closed, the MK4S front fan nose limits usable front Y travel to `~114.6 mm` from `Y_homed` (the top of the Nextruder fits cleanly under the `Y_up = 303..318 mm` top frame, and rear Y-homing clears with `+36 mm` to spare). Full `152 mm` front Y travel requires either opening the front door or using a lower-profile front cooling shroud/blower.

---

## 3. Modified Prusa CORE One L Rear Printhead Cover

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
