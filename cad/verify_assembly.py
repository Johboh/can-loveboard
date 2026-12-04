"""Automated interference, thermal-clearance, and travel-envelope verifier.

Loads an XCAF STEP assembly (default:
``cad/sovol_zero/assembly_example/Sovol_Zero_Nextruder_Assembly_Example.step``)
and runs fast, deterministic checks:

1. Static pairwise interference between custom/modified sub-assemblies
   (carriage mount, rear cover, 5015 cooling, X-endstops) and the rest of the
   assembly (skipping mutually exclusive toggle groups and through-hole screws).
2. Minimum 3D clearance checks on critical hot/tight interfaces (shroud to
   heaterblock/sock, shroud to Part 1, endstops to shroud/heaterblock).
3. Optional ``--travel`` sweep verifying Sovol Zero front-door clearance
   (``Y_max``), right-side X clearance (``X_max``), and X-endstop homing
   against ``05049`` and ``03031`` (``X_min``).

Exits with status 0 if all checks pass, or 1 if any check fails.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from OCP.Bnd import Bnd_Box
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label
from OCP.TDocStd import TDocStd_Document
from OCP.TopLoc import TopLoc_Location
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.collections import Sequence_TDF_Label

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STEP = (
    REPO_ROOT
    / "cad"
    / "sovol_zero"
    / "assembly_example"
    / "Sovol_Zero_Nextruder_Assembly_Example.step"
)

# Sub-assembly prefixes we actively own and validate against all other groups.
CUSTOM_SUBASMS = ("02_", "05_", "06_", "07_", "08_")

# Mutually exclusive toggleable sub-assembly pairs (ignored against each other).
TOGGLE_PAIRS = {
    frozenset(("07_X_Endstop_Stock_Sovol", "08_X_Endstop_Microswitch_Small")),
}

# Known fasteners / hardware that intentionally thread into or pass through
# mounting holes (e.g. stock M3x12 belt-block screws in Part 1 side holes,
# stock M3x18 40 mm fan screws passing through Nextruder_5015_Mount holes).
IGNORE_NAME_KEYWORDS = (
    "M3x12",
    "M3 x 18",
    "M3x18",
    "M3 x 10",
    "M3 x 25",
    "Bolt_",
    "Nut_",
    "belt block",
)

# Sovol Zero 152 x 152 mm travel envelope constants (world mm)
DOOR_SEAL_Z = 471.41
Y_MAX_DZ = 45.26          # parked -> Y = 152 mm
X_MAX_DX = 85.48          # parked -> right X limit
FRONT_RIGHT_PROF_X = 163.0
LEFT_03031_X_MAX = -96.02
LEFT_05049_PROTRUSION_Z = 357.90
LEFT_05049_WALL_X = -80.52


def _get_name(lbl: TDF_Label) -> str:
    attr = TDataStd_Name()
    return (
        attr.Get().ToExtString()
        if lbl.FindAttribute(TDataStd_Name.GetID_s(), attr)
        else ""
    )


def _bbox(shape) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    box = Bnd_Box()
    BRepBndLib.Add_s(shape, box)
    mn, mx = box.CornerMin(), box.CornerMax()
    return (mn.X(), mn.Y(), mn.Z()), (mx.X(), mx.Y(), mx.Z())


def _overlap_vol(sh1, sh2) -> float:
    b1, b2 = Bnd_Box(), Bnd_Box()
    BRepBndLib.Add_s(sh1, b1)
    BRepBndLib.Add_s(sh2, b2)
    if b1.IsOut(b2):
        return 0.0
    common = BRepAlgoAPI_Common(sh1, sh2)
    if not common.IsDone():
        return 0.0
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(common.Shape(), props)
    return max(0.0, float(props.Mass()))


def _min_dist(sh1, sh2) -> float:
    ext = BRepExtrema_DistShapeShape(sh1, sh2)
    ext.Perform()
    return float(ext.Value()) if ext.IsDone() else -1.0


def load_assembly_parts(step_path: Path) -> list[tuple[str, str, object]]:
    """Return list of (subassembly_name, part_name, world_shape)."""
    doc = TDocStd_Document(TCollection_ExtendedString("MDTV-XCAF"))
    reader = STEPCAFControl_Reader()
    reader.SetNameMode(True)
    if reader.ReadFile(str(step_path)) != 1:
        raise RuntimeError(f"Failed to read STEP file: {step_path}")
    reader.Transfer(doc)
    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    roots = Sequence_TDF_Label()
    st.GetFreeShapes(roots)

    items: list[tuple[str, str, object]] = []

    def walk(lbl: TDF_Label, ploc: TopLoc_Location, path: list[str]) -> None:
        loc = ploc.Multiplied(st.GetLocation_s(lbl))
        nm = _get_name(lbl)
        if st.IsReference_s(lbl):
            ref = TDF_Label()
            st.GetReferredShape_s(lbl, ref)
            rnm = _get_name(ref) or nm
            if st.IsAssembly_s(ref):
                cs = Sequence_TDF_Label()
                st.GetComponents_s(ref, cs)
                for i in range(1, cs.Length() + 1):
                    walk(cs.Value(i), loc, path + [rnm])
            else:
                sh = st.GetShape_s(ref)
                if not sh.IsNull():
                    box = Bnd_Box()
                    BRepBndLib.Add_s(sh, box)
                    if not box.IsVoid():
                        sub = path[1] if len(path) >= 2 else (path[0] if path else "")
                        items.append((sub, rnm, sh.Moved(loc)))
        elif st.IsAssembly_s(lbl):
            cs = Sequence_TDF_Label()
            st.GetComponents_s(lbl, cs)
            for i in range(1, cs.Length() + 1):
                walk(cs.Value(i), loc, path + [nm])

    for i in range(1, roots.Length() + 1):
        walk(roots.Value(i), TopLoc_Location(), [])
    return items


def check_static_interference(
    items: list[tuple[str, str, object]], max_overlap: float
) -> list[str]:
    failures: list[str] = []
    # Pre-compute bounding boxes once
    entries = []
    for sub, nm, sh in items:
        # Skip tiny PCB SMD components (only check main PCB + large connectors)
        if sub.startswith("04_") and not any(
            k in nm for k in ("PCB", "XT30", "JST", "Molex", "502584")
        ):
            continue
        b = Bnd_Box()
        BRepBndLib.Add_s(sh, b)
        entries.append((sub, nm, sh, b))

    custom = [e for e in entries if e[0].startswith(CUSTOM_SUBASMS)]
    checked_pairs: set[tuple[int, int]] = set()

    for i, (s1, n1, sh1, b1) in enumerate(custom):
        for j, (s2, n2, sh2, b2) in enumerate(entries):
            if id(sh1) == id(sh2):
                continue
            # Also check intra-subassembly interference inside our custom groups
            # (e.g. Mount <-> Shroud, Mount <-> Blower, Part1 <-> Part2)!
            if s1 == s2 and not s1.startswith(("02_", "06_")):
                continue
            if frozenset((s1, s2)) in TOGGLE_PAIRS:
                continue
            if any(k in n1 or k in n2 for k in IGNORE_NAME_KEYWORDS):
                continue
            # Avoid duplicate checks when both are in CUSTOM_SUBASMS
            key = (min(id(sh1), id(sh2)), max(id(sh1), id(sh2)))
            if key in checked_pairs:
                continue
            checked_pairs.add(key)
            if b1.IsOut(b2):
                continue
            # Stock fan screws in 03_Prusa_Nextruder_Core pass through Mount_5015 holes
            if "Nextruder_5015_Mount" in (n1, n2) and "heatsink-fan" in (n1 + n2):
                # Fan screw solids share the heatsink-fan name; skip < 120 mm^3 screw shafts
                vol = _overlap_vol(sh1, sh2)
                if vol > 120.0:
                    failures.append(f"OVERLAP {s1}/{n1} <-> {s2}/{n2}: {vol:.2f} mm^3")
                continue
            vol = _overlap_vol(sh1, sh2)
            if vol > max_overlap:
                failures.append(f"OVERLAP {s1}/{n1} <-> {s2}/{n2}: {vol:.2f} mm^3")
    return failures


def check_clearances(items: list[tuple[str, str, object]]) -> tuple[list[str], list[str]]:
    by_name = {nm: sh for _, nm, sh in items}
    notes: list[str] = []
    failures: list[str] = []

    rules = [
        ("Nextruder_5015_Shroud", "Nextruder_Nozzle", 2.50, "shroud <-> bare heaterblock (sock margin)"),
        ("Nextruder_5015_Shroud", "Mount_5mm_Part1_FrontPlate", 1.00, "shroud <-> Part 1"),
        ("Nextruder_5015_Shroud", "Stock_X_Limit_Switch_Front", 2.00, "shroud <-> stock X-endstop"),
        ("Nextruder_5015_Shroud", "Microswitch_12p6x6p5_Body", 2.00, "shroud <-> small microswitch"),
        ("Microswitch_12p6x6p5_Body", "Nextruder_Nozzle", 3.00, "small microswitch <-> heaterblock"),
    ]
    for a, b, min_mm, desc in rules:
        if a not in by_name or b not in by_name:
            continue
        d = _min_dist(by_name[a], by_name[b])
        status = "OK" if d >= min_mm else "FAIL"
        notes.append(f"  [{status}] {desc}: {d:.2f} mm (min {min_mm:.2f} mm)")
        if d < min_mm:
            failures.append(f"CLEARANCE {desc}: {d:.2f} mm < {min_mm:.2f} mm")
    return notes, failures


def check_travel(items: list[tuple[str, str, object]]) -> tuple[list[str], list[str]]:
    notes: list[str] = []
    failures: list[str] = []

    # Toolhead parts that travel in X and Y
    head_items = [
        (sub, nm, sh)
        for sub, nm, sh in items
        if sub.startswith(("02_", "03_", "04_", "05_", "06_", "07_", "08_"))
    ]
    z_max = max(_bbox(sh)[1][2] for _, _, sh in head_items)
    door_margin = DOOR_SEAL_Z - (z_max + Y_MAX_DZ)
    notes.append(
        f"  [{'OK' if door_margin >= 2.0 else 'FAIL'}] Front door at Y_max=152: "
        f"Z_max={z_max:.2f} -> {z_max + Y_MAX_DZ:.2f} vs {DOOR_SEAL_Z:.2f} (margin {door_margin:+.2f} mm)"
    )
    if door_margin < 2.0:
        failures.append(f"FRONT_DOOR margin too small: {door_margin:+.2f} mm")

    # Right X clearance (for parts extending into Z > 410 that reach front-right profile Z=459.9 at Y_max)
    front_head_x_max = max(
        _bbox(sh)[1][0] for _, _, sh in head_items if _bbox(sh)[1][2] > 410.0
    )
    right_margin = FRONT_RIGHT_PROF_X - (front_head_x_max + X_MAX_DX)
    notes.append(
        f"  [{'OK' if right_margin >= 2.0 else 'FAIL'}] Right X at X_max (+{X_MAX_DX}): "
        f"X_max={front_head_x_max:.2f} -> {front_head_x_max + X_MAX_DX:.2f} vs {FRONT_RIGHT_PROF_X:.1f} (margin {right_margin:+.2f} mm)"
    )
    if right_margin < 2.0:
        failures.append(f"RIGHT_X margin too small: {right_margin:+.2f} mm")

    # X-endstop homing verification for both switch variants
    pcb_x_min = min(_bbox(sh)[0][0] for sub, nm, sh in items if sub.startswith("04_") and "PCB" in nm)
    p1_x_min = min(_bbox(sh)[0][0] for _, nm, sh in items if "Part1" in nm)
    for sw_sub, sw_label in (
        ("07_X_Endstop_Stock_Sovol", "Stock X-endstop"),
        ("08_X_Endstop_Microswitch_Small", "Small microswitch"),
    ):
        sw_shapes = [sh for sub, _, sh in items if sub == sw_sub]
        if not sw_shapes:
            continue
        x_plunger = min(_bbox(sh)[0][0] for sh in sw_shapes)
        z_min_sw = min(_bbox(sh)[0][2] for sh in sw_shapes)
        z_max_sw = max(_bbox(sh)[1][2] for sh in sw_shapes)
        dx_trig = LEFT_05049_WALL_X - x_plunger
        pcb_gap = (pcb_x_min + dx_trig) - LEFT_03031_X_MAX
        ear_gap = (p1_x_min + dx_trig) - LEFT_05049_WALL_X
        prot_gap = z_min_sw - LEFT_05049_PROTRUSION_Z
        hits_wall = z_min_sw < 372.0 and z_max_sw > 366.0
        ok = (prot_gap >= 2.0) and hits_wall and (pcb_gap >= 2.0) and (ear_gap >= 1.0)
        notes.append(
            f"  [{'OK' if ok else 'FAIL'}] {sw_label}: Z=[{z_min_sw:.1f},{z_max_sw:.1f}] "
            f"(protrusion gap {prot_gap:+.1f} mm), dx={dx_trig:.2f}, "
            f"LoveBoard->03031 {pcb_gap:+.2f} mm, Ear->05049 {ear_gap:+.2f} mm"
        )
        if not ok:
            failures.append(
                f"X_ENDSTOP {sw_label}: prot_gap={prot_gap:+.1f}, wall={hits_wall}, pcb_gap={pcb_gap:+.2f}, ear_gap={ear_gap:+.2f}"
            )
    return notes, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--step", type=Path, default=DEFAULT_STEP, help="Assembly STEP path")
    parser.add_argument("--max-overlap", type=float, default=0.5, help="Max allowed overlap (mm^3)")
    parser.add_argument("--travel", action="store_true", help="Run X/Y travel & endstop sweep checks")
    args = parser.parse_args()

    print(f"Verifying {args.step.name}...")
    items = load_assembly_parts(args.step)
    print(f"  Loaded {len(items)} solid instances.")

    all_failures: list[str] = []

    ov_fails = check_static_interference(items, args.max_overlap)
    if ov_fails:
        print("Static interference: FAIL")
        for f in ov_fails:
            print(f"  {f}")
        all_failures.extend(ov_fails)
    else:
        print(f"Static interference: PASS (0 pairs > {args.max_overlap:.2f} mm^3)")

    clr_notes, clr_fails = check_clearances(items)
    print("Minimum clearances:")
    for n in clr_notes:
        print(n)
    all_failures.extend(clr_fails)

    if args.travel:
        trv_notes, trv_fails = check_travel(items)
        print("Travel & endstop envelope:")
        for n in trv_notes:
            print(n)
        all_failures.extend(trv_fails)

    if all_failures:
        print(f"\nRESULT: FAIL ({len(all_failures)} issue(s))")
        return 1
    print("\nRESULT: PASS (all checks clear)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
