# Mechanical CAD (`can-loveboard v1` + Nextruder)

This directory is split into **generic Nextruder parts** (usable on any printer running a Nextruder with `can-loveboard v1`, such as Voron, RatRig, Sovol Zero, or custom CoreXY builds) and **printer-specific X-carriage mounts**:

### Generic Nextruder Parts (Any Printer)
1. **Modified Rear Printhead Cover (`C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step` / `.stl`)** - Stock Prusa CORE One L rear cover with 3 precision back-wall cutouts for the outward-facing `B.Cu` headers on `can-loveboard v1`.
2. **Unified `250°` Wrap-Around `5015` 5V Part Cooling ([`cooling_5015/`](cooling_5015/))** - Reuses a standard Prusa `5015` (`50x50x15 mm`) 5V 3-pin blower (CORE One / XL+) in a low-profile, support-free 2-piece printable system (rigid 4-corner mount frame + 1-piece smooth curved wrap-around shroud) with zero `90°` bends and `0 mm` lost X/Y travel. The purchased blower is kept in [`references/`](references/) for clearance checks.

### Printer-Specific X-Carriage Mounts
- **[`sovol_zero/`](sovol_zero/)** - 2-piece CNC aluminum (`5.0 mm` and `8.0 mm`) Sovol Zero -> Nextruder carriage, raised X-endstop geometry, Makera CNC guide, and full Sovol Zero 3D assembly example ([`sovol_zero/README.md`](sovol_zero/README.md)).

### CAD Sources, Outputs and Verification

Every generated part has a Builder-mode `build123d` source next to its STEP/STL:

- Run a part with `.venv\Scripts\python cad\<folder>\<part>.py`. Each script writes exactly one STEP and one STL beside the script and a solid, black-outlined, 3-view PNG into `renders/`.
- Assembly scripts (`assemble_*.py`) import the generated part STEPs with `import_step()` and place them with documented transforms; they do not rebuild part geometry. They write the assembled STEP and a 3-view PNG with one colour per component and a legend.
- Integration scripts (`*_integration.py`) are presentation/clearance assemblies: they compose the Nextruder core, `can-loveboard v1` PCB, and modified rear cover, add the relevant cooling or carriage parts at their world placements, and write a separate integration STEP and 3-view PNG. They do not replace the standalone part assemblies.
- [`references/`](references/) holds reference parts used only for assembly and clearance checks. [`references/Blower_5015.step`](references/Blower_5015.step) is the purchased Prusa `5015` 5V blower STEP reference, [`references/nextruder.step`](references/nextruder.step) is the Nextruder core, and the PCB / rear cover are pulled from [`hardware/v1/bom/can-loveboard_v1.step`](../hardware/v1/bom/can-loveboard_v1.step) and [`C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`](C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step).
- [`render.py`](render.py) is the shared solid multi-view PNG renderer: flat fills, black hidden-line-removed outlines, per-part colours, and a common scale across views.
- `cad/verify_geometry.py <generated.step> <reference.step>` compares volume, bounding box, and both boolean directions (`A - B` and `B - A`). Zero residual volume in both directions is the authoritative geometry check; face-count differences are informational because the legacy STEPs contain extra coplanar split faces.

---

## Generic Parts to Print (Any Printer)

| Component | Source File | Manufacturing Method | Recommended Material | Notes |
|---|---|---|---|---|
| **LoveBoard Rear Mount** | `CXL Loveboard mount A4` ([Prusa CORE One L Parts](https://www.printables.com/model/1520379-prusa-core-one-l-full-cad-assembly)) | 3D Print (or stock Prusa part) | **PCCF**, ASA, or ABS | Holds `can-loveboard v1` behind the Nextruder motor. |
| **Modified Rear Printhead Cover** | [`C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl`](C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl) | 3D Print (no supports) | **ASA / ABS** *(or PETG for open frame)* | Adds 3 back-wall cutouts for `J8`, `JP2`, `J9`, `JP1`, `J10`, `J11`. |
| **Part Cooling (`5015` Mount + 1-Piece Shroud)** | [`Nextruder_5015_Mount.stl`](cooling_5015/Nextruder_5015_Mount.stl) + [`Nextruder_5015_Shroud.stl`](cooling_5015/Nextruder_5015_Shroud.stl) | 3D Print (flat, 0 supports) | `Shroud`: **PCCF, ASA, or ABS** *(high-temp required near nozzle)*; `Mount`: PCCF/ASA/PETG | Low front-vertical `5015` blower (`8.5 mm` 4-sided heatsink fan intake gap) + 1-piece smooth C2 curved wrap-around shroud; `0 mm` lost X & Y. |
| **X-Carriage Mount** | Printer-specific (see [`sovol_zero/`](sovol_zero/) for Sovol Zero) | CNC Aluminum *(recommended)* | `6061-T6` / `6082-T6` Aluminum | Holds the Nextruder `3x` `Sloupek M3x12` standoffs and `CXL Loveboard mount A4`. |

---

## 1. Generic `5015` 5V Wrap-Around Part Cooling ([`cooling_5015/`](cooling_5015/))

When adapting the Nextruder to a compact enclosed CoreXY printer, stock CORE One / XL+ rear-mounted shrouds often interfere with custom X-carriages or frame profiles, while tall chutes with sharp `90°` turns add noise and pressure loss. This unified 2-piece printable design reuses the **`5015` (`50x50x15 mm`) 5V 3-pin blower**, mounts it low in front of the `40 mm` heatsink fan on `8.5 mm` standoffs (with the Nextruder heaterblock rotated `90°` to point right `+X`), and sweeps airflow smoothly into a 1-piece wrap-around horseshoe shroud:

- **Files:**
  - [`cooling_5015/Nextruder_5015_Mount.step`](cooling_5015/Nextruder_5015_Mount.step) / [`.stl`](cooling_5015/Nextruder_5015_Mount.stl) - Rigid 4-corner standoff frame bolting to all `4x M3` corners of the `40 mm` heatsink fan (`8.49 mm` open 4-sided perimeter intake `> 1350 mm^2`) with gusseted ears for the `5015` blower (`2x M3`).
  - [`cooling_5015/Nextruder_5015_Shroud.step`](cooling_5015/Nextruder_5015_Shroud.step) / [`.stl`](cooling_5015/Nextruder_5015_Shroud.stl) - Single-piece smooth C2 curved transition duct + low-profile wrap-around horseshoe plenum (`+2.5 mm` above the nozzle tip, `>= +3.0 mm` radial clearance outside a `1.5 mm` silicone sock, open on the rear-left to clear both front-mounted X-endstop variants by `>= +3.5 mm` and `Part 1` by `>= +1.5 mm`). Features an internal `45°` self-supporting pitched V-roof, teardrop flow divider, and downward-angled (`~38°`) outlet slots aimed `~2.0 mm` below the nozzle tip.
  - [`cooling_5015/assemble_5015.py`](cooling_5015/assemble_5015.py) - Imports the two generated STEPs plus [`references/Blower_5015.step`](references/Blower_5015.step) and writes [`Nextruder_5015_Assembly.step`](cooling_5015/Nextruder_5015_Assembly.step).
  - [`cooling_5015/assemble_5015_integration.py`](cooling_5015/assemble_5015_integration.py) - Integration assembly with the Nextruder core, rotated `+X` [`references/nextruder_nozzle.step`](references/nextruder_nozzle.step), `can-loveboard v1` PCB, and modified rear cover -> [`Nextruder_5015_Integration.step`](cooling_5015/Nextruder_5015_Integration.step).
- **Thermal & Envelope Highlights:**
  - **Smooth Low-Noise Airflow:** Short `14.3 mm` C2 spline transition from the centered `5015` snout into a continuous unobstructed curved horseshoe channel with teardrop flow divider.
  - **Cools the Part, Not the Nozzle:** Upper inner wall shields the silicone-socked heaterblock while lower converging slots blow downward below the nozzle tip.
  - **Zero Lost X & Zero Lost Y on Sovol Zero:** Blower stays within `X = [18.9, 71.8]` (`+5.7 mm` right clearance) and `Z_max = 421.8 mm` (`+4.33 mm` front door margin at `Y = 152 mm`).
- **Print Settings (100% Support-Free):**
  - Both parts are pre-oriented flat on the build plate (`Mount`: front face down; `Shroud`: flat bottom face down with `45°` self-supporting internal V-roof and `< 38°` curved duct overhang).
  - Print `Shroud` in **PCCF, ASA, or ABS** (`0.20 mm` layers, `3` perimeters, `20%` infill, **0 supports**). `Mount` can be printed in PCCF, ASA, ABS, or PETG.
- **Fasteners:** `4x M3x25` or `M3x30` SHCS (counterbored flush inside `Mount` standoffs into heatsink fan corners), `2x M3x20` + nuts (for `5015` blower ears), and `2x M3x8` (bolting `Shroud` retention tabs to `Mount`).

![5015 Cooling Assembly](cooling_5015/renders/Nextruder_5015_Assembly.png)

![5015 cooling integrated on the Nextruder](cooling_5015/renders/Nextruder_5015_Integration.png)

*Integration view: the reference Nextruder (steel core, brass `+X` nozzle, teal LoveBoard PCB, red rear cover) with the blue `5015` mount frame, orange 1-piece wrap-around shroud, and grey reference blower in place.*

| `Nextruder_5015_Mount` | `Nextruder_5015_Shroud` |
| :---: | :---: |
| ![5015 Mount](cooling_5015/renders/Nextruder_5015_Mount.png) | ![5015 Shroud](cooling_5015/renders/Nextruder_5015_Shroud.png) |

---

## 2. Modified Prusa CORE One L Rear Printhead Cover (Generic)

### Files
- [`C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`](C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step) - Modified B-Rep STEP solid (exact OpenCASCADE boolean cuts).
- [`C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl`](C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.stl) - Ready-to-slice high-resolution STL mesh (`0.04 mm` linear deflection).
- [`cover_3d_views.png`](cover_3d_views.png) & [`cover_cutout_preview.png`](cover_cutout_preview.png) - 3-angle 3D render and top-down PCB/header cutout alignment map.

![Modified Rear Cover 3D Views](cover_3d_views.png)

![Modified Rear Cover Cutout Alignment](cover_cutout_preview.png)

### What Changed vs. Stock `C1L_PRINTHEAD_COVER_REAR_E1_v5.step`

On `can-loveboard v1`, all 8 stock Nextruder Molex SMT connectors and `J7` (`XT30(2+2)`) stay on the inward-facing front side (`F.Cu`), while the 6 extra through-hole headers (`J8`, `JP2`, `J9`, `JP1`, `J10`, `J11`) are mounted on the outward-facing rear side (`B.Cu`) inside the cover cavity.

Every `B.Cu` header clears all interior ribs and screw bosses of the stock cover with `0` collisions, and all unplugged headers (`JP1`, `JP2`, `J9`, unplugged `J8`) already fit completely inside the unmodified cavity. To allow plugged JST-XH cables (`~9.8 mm` + bend radius) to exit cleanly and provide tool-free access to jumpers, USB flashing, and SWD without unscrewing the cover, **3 rounded-rectangle cutouts were cut exclusively through the `1.50 mm`-thick outer rear wall** (`Z_cover = -4.50 mm` to `-3.00 mm`):

| Cutout | Backside (`B.Cu`) Headers | Size (`W x H`) | Corner Fillet | PCB Coordinates (`X`, `Y`) | Cover Coordinates (`X`, `Y`) | Purpose |
|---|---|---:|---:|---|---|---|
| **Window 1 (Bottom)** | `J10` (`ENDSTOP`, `B3B-XH-A`) + `J11` (`24V FAN`, `B3B-XH-A`) | `22.9 x 8.3 mm` | `R 1.5 mm` | `X [27.3, 50.2]`, `Y [4.3, 12.6]` | `X [-10.7, +12.2]`, `Y [10.05, 18.35]` | Direct cable entry/exit and latch clearance for permanently connected X-endstop and 24 V aux fan plugs |
| **Window 2 (Top)** | `J8` (`USB`, `B4B-XH-A`) + `JP2` (`BOOT`, `2.54 mm 1x2`) + `J9` (`SWD`, `1.27 mm 1x5`) | `18.5 x 11.6 mm` | `R 1.5 mm` | `X [35.8, 54.3]`, `Y [28.6, 40.2]` | `X [-2.2, +16.3]`, `Y [34.35, 45.95]` | Tool-free access to install the `BOOT` shunt and plug the 4-pin JST-XH USB flashing cable or SWD debugger |
| **Window 3 (Mid-Right)** | `JP1` (`120R` CAN jumper, `2.54 mm 1x2`) | `5.0 x 7.4 mm` | `R 1.2 mm` | `X [21.5, 26.5]`, `Y [10.3, 17.7]` | `X [-16.5, -11.5]`, `Y [16.05, 23.45]` | Removes the thin `2 mm` bar between the two lower stock hex vents directly over `JP1` so the `120 Ω` CAN shunt can be toggled from outside |

- **Unchanged Geometry:** All M3 mounting screw holes, counterbores, nut traps, cable-clamp arch, perimeter skirt, and internal ribs are 100% unchanged from the stock Prusa `C1L_PRINTHEAD_COVER_REAR_E1_v5.step`.
- **Printing Recommendations:** PETG, ASA, or ABS (ASA/ABS recommended for enclosed printers), outer rear face (`Z_cover = -4.50 mm`) flat on the build plate, `0.20 mm` layers, `3` perimeters, `20-25%` infill, no supports required for the 3 cutouts.

---

## 3. Printer-Specific Mounts

- **Sovol Zero:** See [`sovol_zero/README.md`](sovol_zero/README.md) for the `5.0 mm` and `8.0 mm` CNC aluminum X-carriage mounts, full `152 x 152 mm` bed / front-door / X-endstop verification, Makera CNC operations, and the full Sovol Zero 3D assembly example.

---

## Attribution

- Rear cover derived from Prusa Research's official `C1L_PRINTHEAD_COVER_REAR_E1_v5.step` ([Prusa CORE One L Full CAD Assembly](https://www.printables.com/model/1520379-prusa-core-one-l-full-cad-assembly)).
