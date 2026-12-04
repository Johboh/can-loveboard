# Sovol Zero -> Prusa Nextruder Mount & Full Fit Verification

This folder contains all **Sovol Zero-specific** CAD required to mount a Prusa Nextruder with `can-loveboard v1` onto a Sovol Zero:
1. **2-Piece CNC Aluminum Carriage** in **two uniform plate thicknesses**:
   - [`mount_5mm/`](mount_5mm/) - Lightweight **`5.0 mm`** variant (`44.2 g` total, zero rear flip pockets, rear-bolted `10 mm` F-F standoffs + printable `3.0 mm` LoveBoard spacer, front-mounted dual X-endstop ear).
   - [`mount_8mm/`](mount_8mm/) - Heavy-duty **`8.0 mm`** variant (`67.8 g` total, standard `ISO 4762` `M3` SHCS counterbores, `2.5 mm` walls around every side-edge thread).
2. **Full Sovol Zero 3D Assembly Example ([`assembly_example/`](assembly_example/))** - Instanced, colored AP214 STEP combining the Sovol Zero frame/gantry, `5.0 mm` CNC mount (`10 mm` F-F standoffs + `3.0 mm` printed LoveBoard spacer), raised X-endstop, Nextruder core, `can-loveboard v1`, generic modified rear cover (`../`), and both toggleable generic `5015` cooling options (`../cooling_5015/` and `../cooling_5015_right/`).

For **generic Nextruder parts** (modified rear cover and `5015` 5V part cooling), see [`../README.md`](../README.md).

---

## Sovol Zero Parts Summary

| Component | Source File | Manufacturing Method | Recommended Material | Notes |
|---|---|---|---|---|
| **X-Carriage Mount** (`Part 1` + `Part 2`) | [`mount_5mm/`](mount_5mm/) or [`mount_8mm/`](mount_8mm/) | **CNC Mill** *(recommended)* or 3D Print (`*_FitTest_1Piece.stl`) | **`6061-T6` / `6082-T6` Aluminum** *(or **PCCF / PPA-CF** if 3D printed)* | CNC aluminum strongly preferred for load-cell bed-tap rigidity and low resonance; see [No-CNC 3D-Printed Carriage Option](#no-cnc-3d-printed-carriage-option) below. |
| **LoveBoard Rear Spacer (`5.0 mm` Variant)** | [`mount_5mm/Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer.stl`](mount_5mm/Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer.stl) | 3D Print | **PCCF, ASA, or ABS** (`100%` infill / `4` perimeters) | Bridges the `3.00 mm` rear gap between Part 1 and `CXL Loveboard mount A4` when using `10 mm` F-F standoffs on the `5.0 mm` carriage. |
| **Generic Nextruder Parts** | [`../cooling_5015/`](../cooling_5015/), [`../C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl`](../C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl), `CXL Loveboard mount A4` | 3D Print | **PCCF, ASA, or ABS** | Reuses Prusa `5015` 5V blower; **`0 mm` lost X & `0 mm` lost Y** on Sovol Zero. |

---

## 1. Sovol Zero Carriage Variants (`5.0 mm` & `8.0 mm`)

### Variant Comparison (`6061-T6` / `6082-T6` Aluminum)

| Feature | `5.0 mm` Variant ([`mount_5mm/`](mount_5mm/)) | `8.0 mm` Variant ([`mount_8mm/`](mount_8mm/)) |
|---|---|---|
| **Part 1 (`FrontPlate`)** | `58.50 x 56.00 x 5.00 mm` (`30.6 g`) | `61.50 x 48.45 x 8.00 mm` (`47.4 g`) |
| **Part 2 (`TopBridge`)** | `43.93 x 24.90 x 5.00 mm` (`13.6 g`) | `43.93 x 23.40 x 8.00 mm` (`20.5 g`) |
| **Combined Aluminum Mass** | **`44.2 g`** (lowest inertia) | **`67.8 g`** (highest thread/joint margin) |
| **Single-Plate Nested Size (`4.0 mm` gap)** | `58.50 x 84.90 x 5.00 mm` | `61.50 x 75.85 x 8.00 mm` |
| **Nextruder Standoffs** | `3x 10 mm` double-female (F-F) bolted from rear (`Ø3.40 mm` clearance holes + `3x M3x8` low-profile screws) + printable `3.0 mm` rear LoveBoard spacer | `3x` stock Prusa `Sloupek M3x12` M-F standoffs threaded into `Ø2.50 mm` tapped `M3` holes |
| **Nozzle `Z_front` vs. Stock Sovol Zero (`387.64 mm`)** | `382.82 mm` (`-4.82 mm` less overhang) | `386.32 mm` (`-1.32 mm` less overhang) |
| **Nozzle `Y_up` vs. Stock Sovol Zero (`130.00 mm`)** | `146.00 mm` (`+16.0 mm`) | `149.00 mm` (`+19.0 mm`) |
| **Raised X-Endstop Clearance Above Nozzle** | Switch bottom **`+6.50 mm`**, Ear **`+7.50 mm`** | Switch bottom **`+3.50 mm`**, Ear **`+4.50 mm`** |
| **Counterbore Fasteners (Joint & `MGN9H`)** | Low-profile `M3` (`DIN 7984` / `ISO 7380`, `Ø5.8 x 2.0 mm` c'bore, `3.0 mm` web) | Standard `M3` SHCS (`ISO 4762`, `Ø6.0 x 3.2 mm` c'bore, `4.8 mm` web) |
| **Wall Around `M3` Side-Edge Threads** | `1.00 mm` per side (tighter; thread-mill or tap carefully) | **`2.50 mm` per side** (very forgiving to drill & tap) |
| **Rear Flip Pocket on Part 1** | **None** (zero rear flip required) | 1 single top rear relief step (`2.0 mm` LoveBoard clearance; zero ear pocket needed) |
| **3D Audit (`SOVOL_ZERO_3D_full` + `C1P_Head`)** | `0` hole clashes, `0` 3D collisions | `0` hole clashes, `0` 3D collisions |

### Files in Each Variant Subfolder (`mount_5mm/` & `mount_8mm/`)
- `*_P1_FrontPlate.py` / `.step` / `.stl` - Part 1 source and outputs, oriented flat on XY (front face up).
- `*_P2_TopBridge.py` / `.step` / `.stl` - Part 2 source and outputs, oriented flat on XY (top `MGN9H` counterbore face up).
- `Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer.py` / `.step` / `.stl` *(`mount_5mm/` only)* - Printable `3.00 mm` rear spacer (`18.6 x 6.6 x 3.0 mm`, `2x Ø3.40 mm` holes at `12.0 mm` pitch) that bridges the `3.0 mm` gap between Part 1 and `CXL Loveboard mount A4` when using `10 mm` F-F standoffs.
- `*_SinglePlate_Nested.step` - Both Part 1 and Part 2 nested flat together (`4.00 mm` gap) for single-plate machining in one setup.
- `*_Assembly.step` - Assembled Part 1 + Part 2 in Sovol Zero world coordinates.
- `*_FitTest_1Piece.stl` - Fused 1-piece STL for quick 3D-printed fit testing (or no-CNC plastic build).
- `assemble_5mm.py` / `assemble_8mm.py` - Import the generated part STEPs and write the assembly, nested, and fit-test outputs.
- `assemble_5mm_integration.py` / `assemble_8mm_integration.py` - Integration assemblies: compose the Nextruder core + `can-loveboard v1` PCB + modified rear cover via `../../references/nextruder.py`, place Part 1 + Part 2 at their world transforms, and write `*_Integration.step` plus a coloured 3-view integration PNG.
- `renders/*.png` - Solid, black-outlined, 3-view PNG renders of the parts, assembly (one colour per part with a legend), nested layout, fit-test piece, and 3-view Nextruder integration.

Run the part sources with `.venv\Scripts\python <part>.py`, then run the assembly script with `.venv\Scripts\python assemble_5mm.py` (or `assemble_8mm.py`). The assembly transforms are the exact legacy Sovol Zero placements; `cad/verify_geometry.py` reports zero both-way boolean residuals against the legacy assembly and nested STEPs. Assembly PNGs use [`../render.py`](../render.py), which draws a common-scale isometric/front-right/rear-left set with per-part colours. Run `assemble_5mm_integration.py` / `assemble_8mm_integration.py` for the Nextruder integration renders.

| `5.0 mm` Mount on Nextruder | `8.0 mm` Mount on Nextruder |
| :---: | :---: |
| ![5mm Mount integration](mount_5mm/renders/Sovol_Zero_Nextruder_Mount_5mm_Integration.png) | ![8mm Mount integration](mount_8mm/renders/Sovol_Zero_Nextruder_Mount_8mm_Integration.png) |

| `5.0 mm` 2-Piece Assembly (isometric) | `8.0 mm` 2-Piece Assembly (isometric) |
| :---: | :---: |
| ![5mm Mount isometric](mount_5mm/renders/Sovol_Zero_Nextruder_Mount_5mm_Assembly.png) | ![8mm Mount isometric](mount_8mm/renders/Sovol_Zero_Nextruder_Mount_8mm_Assembly.png) |

| `5.0 mm` Single-Plate Nested Layout | `8.0 mm` Single-Plate Nested Layout |
| :---: | :---: |
| ![5mm Nested isometric](mount_5mm/renders/Sovol_Zero_Nextruder_Mount_5mm_SinglePlate_Nested.png) | ![8mm Nested isometric](mount_8mm/renders/Sovol_Zero_Nextruder_Mount_8mm_SinglePlate_Nested.png) |

| `5.0 mm` Fused Fit-Test Piece | `8.0 mm` Fused Fit-Test Piece |
| :---: | :---: |
| ![5mm FitTest isometric](mount_5mm/renders/Sovol_Zero_Nextruder_Mount_5mm_FitTest_1Piece.png) | ![8mm FitTest isometric](mount_8mm/renders/Sovol_Zero_Nextruder_Mount_8mm_FitTest_1Piece.png) |

| `5.0 mm` Printed `3.0 mm` LoveBoard Rear Spacer |
| :---: |
| ![5mm LoveBoard Spacer](mount_5mm/renders/Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer.png) |

---

### No-CNC 3D-Printed Carriage Option

Builders without access to a CNC mill can 3D-print the fused 1-piece carriage (`Sovol_Zero_Nextruder_Mount_8mm_FitTest_1Piece.stl` recommended for maximum wall thickness and screw engagement, or the `5mm` version):
- **Required Material:** Print in a stiff, high-temperature carbon-fiber-filled engineering filament such as **PCCF**, **PPA-CF**, or **PET-CF** (`0.20 mm` layer height, `5` perimeters, `40-50%` gyroid infill, `M3` heat-set inserts or direct self-tapping/nuts where accessible). Avoid PLA/PETG in an enclosed Sovol Zero chamber.
- **Important Mechanical Caveat:** **Plastic is not preferable over CNC aluminum for this mount.** Because the Prusa Nextruder uses an integrated **load cell** that probes the bed by physically tapping the nozzle into the build plate, any compliance, cantilever flex, or thermal creep in a printed carriage directly degrades Z-probe repeatability and lowers X/Y input-shaper resonance frequencies. Treat a 3D-printed carriage as a fit-test or temporary bridge until an aluminum carriage can be machined.

---

### Recommended Aluminum Alloy & Ideal Stock Size (`10 mm` Increments)

- **Recommended Alloys:** **`6061-T6`** or **`6082-T6`** (`6082-T6` is the standard European structural equivalent to `6061-T6`, breaks chips cleanly, and holds crisp `M3` threads). Avoid softer architectural `6060-T6`, which tends to gum up small single-flute bits and strips `M3` threads more easily.
- **Best Stock Sizes (when picking freely in `10 mm` steps, to machine BOTH Part 1 and Part 2 together on one plate with a `3.175 mm` / `1/8"` endmill):**
  - **Superglue + painter's tape workholding:** **`90 x 100 x 5 mm`** / **`100 x 100 x 5 mm`** (or `8 mm`) - generous perimeter margin around the `~62 x 77 mm` nested layout with minimal scrap.
  - **Toe/step clamp workholding (recommended universal blank size):** **`100 x 100 x 5 mm`** or **`120 x 100 x 5 mm`** (and `8 mm` equivalents) - wide clamping zones on the left and right edges, cutting cleanly from standard `100 mm`-wide flat bar stock.

---

### Sovol Zero Clearance & Endstop Verification (`152 x 152 mm` Bed)
- **Zero Rear Y-Homing Collisions:** At `Y_homed` (X-beam rear touching the Sovol Zero Y-limit switch at `Z = 231.36 mm`), `can-loveboard` + modified rear cover sit cleanly above Sovol's `back middle profile` (`Y_up = 151..166 mm`) and `+36 mm` in front of `back top profile` (`Z = 189.9 mm`).
- **Closed Front Door (`Y_max = 152 mm`) with Generic `5015` Cooling (`../cooling_5015/`):** Parked `Z_max = 419.80 mm` reaches `465.06 mm` at full `Y = 152 mm`, leaving **`+6.35 mm` clearance** behind the closed Sovol Zero front door seal (`471.41 mm`) for **`0 mm` lost Y travel**.
- **Front-Mounted Dual X-Limit Switch (`5.0 mm` Variant, `0 mm` Lost Printable X):** On the `5.0 mm` carriage, Part 1's lower-left ear extends to `X = 11.45` (`+7.55 mm` left) and mounts the X-endstop on the **front face** (`Z = 367.82 mm`, `+9.92 mm` ahead of `JXHMP4602-05049`'s `Z <= 357.90 mm` upper protrusion), triggering squarely on the solid `X = -80.52 mm` stop wall (`Z = [366, 372]`) with **`+6.66 mm`** (`+7.5 mm` with small switch) clearance between `can-loveboard v1` and `JXHMP4602-03031-a`. Two hole patterns are provided side-by-side:
  - **Stock Sovol Zero switch (`JXHMP4602-12019-g`):** Flipped `180°` vertically, shifted `4.0 mm` left (`2x Ø2.50 mm` M3 tapped holes at `(18.55, 157.76)` and `(18.58, 167.26)`, `9.50 mm` spacing; switch bottom `+6.50 mm` above the `5.0 mm` nozzle).
  - **Compact `12.6 x 6.5 x 5.7 mm` lever microswitch:** `2x Ø2.20 mm` M2 clearance holes + rear M2 nuts at `(14.50, 159.25)` and `(14.50, 165.75)` (`6.50 mm` spacing; switch bottom `+10.2 mm` above nozzle, `14.6 mm` from nozzle center for maximum thermal margin).
- **Stock Sovol Zero Belt Blocks Reused Unchanged:** Both factory belt clamp blocks (`JXHSV05P-06025-d`) bolt directly to the left (`X = 23.52`) and right (`X = 67.45`) side faces of Part 1 (`2x M3` tapped holes per side, `5.5 mm` deep, centered dead-middle on the plate thickness at `Z = 365.32`, `Y_up = 175.70 / 197.70`), keeping factory CoreXY belt planes and tension untouched.

---

### Hardware List (Sovol Zero Carriage Assembly)
- **Part 1 <-> Part 2 joint:**
  - `5.0 mm` variant: `4x M3x10` low-profile SHCS (`DIN 7984`) or `ISO 7380` button-head screws.
  - `8.0 mm` variant: `4x M3x10` or `M3x12` standard SHCS (`ISO 4762`).
- **Part 2 -> `MGN9H` rail block:**
  - `5.0 mm` variant: `4x M3x6` or `M3x8` low-profile SHCS (`DIN 7984`) or `ISO 7380` button-head screws.
  - `8.0 mm` variant: `4x M3x10` standard SHCS (`ISO 4762`).
- **Stock Sovol Zero parts reused:** `2x` belt clamp blocks (`JXHSV05P-06025-d`) + `4x M3x12` SHCS, `1x` X-limit switch (`JXHMP4602-12019-g`, flipped `180°` vertically) + mounting screws (`M3` tapped or `M2.5` + nut).
- **Nextruder standoffs & `CXL_Loveboard_mount_A4`:**
  - `5.0 mm` variant: `3x 10 mm` M3 double-female (F-F) hex standoffs bolted from the rear of Part 1 (`3x M3x8` low-profile `DIN 7984` / `ISO 7380` screws) and from the front into the heatsink (`3x M3x10` screws), plus the printable `3.0 mm` rear spacer (`Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer.stl`) secured with `2x M3x12` screws into Part 1's tapped LoveBoard holes.
  - `8.0 mm` variant: `3x` stock Prusa `Sloupek M3x12` M-F standoffs + `3x M3x10` heatsink screws, and `2x M3x10` screws for `CXL_Loveboard_mount_A4`.
- **Generic `5015` cooling fasteners:** `3x M3x25` + `2x M3`.

---

### Step-by-Step CNC Operation Sequence

Every internal corner radius is `>= 2.0 mm` and all holes use a single unified `M3` fastener size (`Ø2.50 mm` tap pilot / `Ø3.40 mm` clearance / `Ø5.8-6.0 mm` counterbore).

1. **Op 1 - Primary Flat Face (Both Part 1 & Part 2 together on one plate using `*_SinglePlate_Nested.step`):**
   - Clamp or tape a `100 x 100` or `120 x 100 mm` plate (`5.0 mm` or `8.0 mm` thick) flat on the spoilboard/fixture plate with zero thickness facing needed.
   - Drill/bore all `Ø2.50 mm` through holes on Part 1 (`2x` LoveBoard mount, `2x` raised X-limit switch; plus `3x` Nextruder standoffs on `8.0 mm` only) and thread-mill (or hand-tap later) `M3`.
   - Bore all `Ø3.40 mm` through holes (`4x` joint holes on Part 1, `4x` `MGN9H` holes on Part 2, plus `3x` rear-bolted Nextruder standoff holes on `5.0 mm` Part 1) and counterbores on Part 1 (`4x` joint holes) and Part 2 (`4x` `MGN9H` holes).
   - Chamfer top hole edges (`0.2-0.3 mm`), then run the outer 2D contour cutouts for both Part 1 and Part 2 (use holding tabs or bolt through cleared holes into a sacrificial fixture).
2. **Op 2 - Part 1 Top Rear Relief Step (`8.0 mm` variant ONLY; skip completely on `5.0 mm` variant):**
   - Flip Part 1 `180°` (rear face up) in a vice or soft jaws and probe the corner.
   - Mill the single `2.00 mm` deep LoveBoard clearance step across the top rear (`Y_up >= 206.25 mm`, leaving `6.00 mm` wall so `CXL Loveboard mount` seats flush).
3. **Op 3 - Part 1 Left Side Edge (Belt Clamp Holes):**
   - Stand Part 1 vertically in a vice with the **left side edge** (`X = 23.52`) facing up, leveled on parallels.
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
| **Outer Contours & `8 mm` Top Rear Step** | **Single-Flute 'O' Metal Bit `3.175 x 12 mm`** | Use adaptive / helical entry (`2°` ramp), shallow axial DOC (`0.20-0.30 mm`), `25-35%` stepover (`~0.8-1.1 mm`), and a light `0.10 mm` radial spring finishing pass. Leave `3-4` tabs (`0.8 mm` tall) on Op 1 cutouts. |
| **Tight Counterbores (`Ø5.8-6.0 mm`) & `Ø3.4 mm` Holes** | **Single-Flute 'O' Metal Bit `2.0 x 8 mm`** | Helical bore `Ø3.40 mm` holes (`0.15-0.20 mm` pitch per rev) and circular-pocket counterbores (`Ø5.80 x 2.00 mm` for `5 mm` or `Ø6.00 x 3.20 mm` for `8 mm`) with a light spring finish pass for crisp screw seating. |
| **`M3` Tap Pilot Holes (`Ø2.50 mm`)** | **TiN Coating Drill Bit `2.5 mm`** *(or helical bore w/ `2.0 x 8 mm`)* | Peck drill (`0.5-1.0 mm` peck depth, full retract) to evacuate aluminum chips cleanly, especially on blind `5.5-6.0 mm` side-edge holes in Ops 3-5. |
| **`M3` Internal Threads** | **Thread Milling Bit `M3 (d2.4 mm) x 9 mm`** *(or manual `M3x0.5` tap)* | Climb-mill from bottom up in `2-3` radial passes (`0.50 mm` pitch) for smooth, zero-breakage `M3` threads in aluminum. Alternatively, hand-tap after Op 5 using cutting oil/WD-40 (`1/2` turn in, `1/4` turn back). |
| **Edge Deburring & Hole Lead-In** | **Chamfering Bit `90°`** | Run a `0.25-0.30 mm` chamfer pass on all top contours and drilled holes before thread milling so screws start cleanly and edges are safe to handle. |

**General Makera Aluminum Tips:**
- **Chip evacuation:** Keep air assist/vacuum running and apply a light mist/spritz of IPA or WD-40 during slotting and blind drilling to prevent Built-Up Edge (BUE) on single-flute cutters.
- **Workholding for Ops 3-5:** Use a low-profile precision vice with step parallels so the `5.0 mm` / `8.0 mm` edge sits dead-level and protrudes only `~2-3 mm` above the jaws for maximum rigidity.

---

## 2. Full Sovol Zero 3D Assembly Example ([`assembly_example/`](assembly_example/))

- [`assembly_example/Sovol_Zero_Nextruder_Assembly_Example.step`](assembly_example/Sovol_Zero_Nextruder_Assembly_Example.step) - Instanced, colored AP214 STEP assembly organized into 9 named sub-assemblies:
  1. `01_Sovol_Zero_Frame_And_Gantry` - Sovol Zero frame, motors, Y-rails, X-beam, `MGN9H` block, left & right X-idler mounting seats (`JXHMP4602-05049` / `05050`), and reused stock belt clamp blocks + `M3x12` screws.
  2. `02_Sovol_Zero_Nextruder_Mount_5mm` - 2-piece `5.0 mm` CNC aluminum carriage (`Part 1` with `Ø3.40 mm` standoff clearance holes and extended dual-switch ear + `Part 2`), `3x 10 mm` double-female (F-F) hex standoffs, and the printable `3.0 mm` rear LoveBoard spacer (`Mount_5mm_LoveBoard_Spacer_3mm`).
  3. `03_Prusa_Nextruder_Core` - Prusa Nextruder heatsink, [`nextruder_nozzle.step`](../references/nextruder_nozzle.step) (`Nextruder_Nozzle` + heaterblock), planetary gearbox, extruder motor, heatsink fan, and `CXL Loveboard mount A4 v11` (cleaned of the stray breakaway plug body so `J14` and `J2` clear with `0` overlap; stock `12 mm` `Sloupek` standoffs replaced by the `10 mm` F-F standoffs in sub-assembly 02).
  4. `04_can_loveboard_v1_PCB` - Full 3D `can-loveboard v1` KiCad PCB seated flush on the LoveBoard mount (`0` interference with both mount and modified rear cover; all 6 `B.Cu` headers aligned behind the 3 rear cutouts).
  5. `05_C1L_Rear_Cover_Modified_can_loveboard` - Generic modified rear printhead cover (`../`) with the 3 back-wall cutouts.
  6. `06_5015_Cooling_Front` - Generic [`Nextruder_5015_Mount`](../cooling_5015/Nextruder_5015_Mount.step), generic [`Nextruder_5015_Shroud`](../cooling_5015/Nextruder_5015_Shroud.step), and `Prusa_5015_5V_Blower` (`0 mm` lost X and `0 mm` lost Y travel).
  7. `07_5015_Cooling_Right` - Toggleable alternative right-side cooling option ([`Nextruder_5015_Right_Mount`](../cooling_5015_right/Nextruder_5015_Right_Mount.step), [`Nextruder_5015_Right_Shroud`](../cooling_5015_right/Nextruder_5015_Right_Shroud.step), and `Prusa_5015_5V_Blower`). Toggle visibility between sub-assemblies `06` and `07` to compare both cooling layouts while keeping `Nextruder_Nozzle` visible in sub-assembly `03`.
  8. `08_X_Endstop_Stock_Sovol` - Toggleable front-mounted stock Sovol Zero X-limit switch (`JXHMP4602-12019-g`, shifted `4.0 mm` left, bolted to Part 1's `2x M3` tapped holes).
  9. `09_X_Endstop_Microswitch_Small` - Toggleable compact `12.6 x 6.5 x 5.7 mm` lever microswitch (`6.5 mm` pitch, bolted to Part 1's `2x Ø2.20 mm` M2 clearance holes with rear M2 nuts). Toggle visibility between sub-assemblies `08` and `09` to compare both switch options.
- [`assembly_example/Assembly_Example_views.png`](assembly_example/Assembly_Example_views.png) & [`assembly_example/assembly_example_preview.png`](assembly_example/assembly_example_preview.png) - 3-angle 3D toolhead/gantry render and full-frame envelope verification.

![Sovol Zero Nextruder 3D Assembly Views](assembly_example/Assembly_Example_views.png)

![Sovol Zero Nextruder Full Assembly Example](assembly_example/assembly_example_preview.png)

---

## Attribution

- Sovol Zero carriage and full-bed envelope clearances verified against Sovol's official `SOVOL_ZERO_3D_full.step` assembly.
