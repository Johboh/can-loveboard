"""Nextruder 5015 part-cooling mount frame (Option A - low front-vertical).

Bolts rigidly to all four M3 corners of the Nextruder 40 mm heatsink fan
(32.0 x 32.0 mm pattern) with 8.49 mm standoffs, leaving a wide-open 4-sided
perimeter intake (> 1350 mm^2) for the heatsink fan while positioning the
5015 blower low and centered directly above the nozzle (0 mm lost X & Y).

Print flat on XY (front blower-mounting face on the bed, standoffs pointing
up) in ASA, ABS, or PCCF with zero supports.
"""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import (
    BuildPart,
    BuildSketch,
    Circle,
    Cylinder,
    Locations,
    Mode,
    Plane,
    RectangleRounded,
    extrude,
    make_hull,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
PLATE_THICKNESS: float = 3.00
STANDOFF_TOTAL_Z: float = 8.49  # world Z = 406.82 -> 398.33 (40 mm fan front)
STANDOFF_OD: float = 7.60
M3_CLEARANCE_D: float = 3.40

# 40 mm heatsink fan M3 hole pattern (local XY, centered on fan center)
FAN_HOLES: tuple[tuple[float, float], ...] = (
    (-16.0, -16.0),
    (-16.0, 16.0),
    (16.0, -16.0),
    (16.0, 16.0),
)

# 5015 blower M3 mounting holes in mount local XY:
# world (25.00, 218.00) -> (+17.50, +26.50)
# world (68.00, 180.00) -> (-25.50, -11.50)
BLOWER_HOLES: tuple[tuple[float, float], ...] = (
    (17.50, 26.50),
    (-25.50, -11.50),
)
BLOWER_BOSS_OD: float = 9.00

PART_NAME = "Nextruder_5015_Mount"


def build_mount():
    with BuildPart() as part:
        # 1. Flat front base plate (Z = [0, 3.0]): 40 mm frame + gusseted ears
        with BuildSketch(Plane.XY):
            RectangleRounded(40.0, 40.0, 4.0)
            # Top-left blower ear gusseted to top-left fan corner (+16, +16)
            with BuildSketch(Plane.XY, mode=Mode.PRIVATE) as ear1:
                with Locations((16.0, 16.0)):
                    Circle(4.5)
                with Locations((8.0, 18.0)):
                    Circle(3.5)
                with Locations(BLOWER_HOLES[0]):
                    Circle(BLOWER_BOSS_OD / 2)
            make_hull(ear1.sketch.edges())
            # Bottom-right blower ear gusseted to bottom-right fan corner (-16, -16)
            with BuildSketch(Plane.XY, mode=Mode.PRIVATE) as ear2:
                with Locations((-16.0, -16.0)):
                    Circle(4.5)
                with Locations((-16.0, -4.0)):
                    Circle(4.0)
                with Locations(BLOWER_HOLES[1]):
                    Circle(BLOWER_BOSS_OD / 2)
            make_hull(ear2.sketch.edges())
            # Large central lightening / airflow cutout
            Circle(16.0, mode=Mode.SUBTRACT)
        extrude(amount=PLATE_THICKNESS)

        # 2. Four 8.49 mm standoffs to the 40 mm heatsink fan corners
        for hx, hy in FAN_HOLES:
            with Locations((hx, hy, STANDOFF_TOTAL_Z / 2)):
                Cylinder(STANDOFF_OD / 2, STANDOFF_TOTAL_Z)

        # 3. Drill all 4x fan M3 clearance holes & 2x blower M3 clearance holes
        for hx, hy in FAN_HOLES:
            with Locations((hx, hy, STANDOFF_TOTAL_Z / 2)):
                Cylinder(M3_CLEARANCE_D / 2, STANDOFF_TOTAL_Z + 1.0, mode=Mode.SUBTRACT)

        for bx, by in BLOWER_HOLES:
            with Locations((bx, by, PLATE_THICKNESS / 2)):
                Cylinder(M3_CLEARANCE_D / 2, PLATE_THICKNESS + 1.0, mode=Mode.SUBTRACT)

    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    mount = build_mount()
    export_part(
        mount,
        PART_NAME,
        here,
        color=PART_COLORS["blue"],
        label="Nextruder 5015 Mount Frame",
    )
    print(f"{PART_NAME}: volume={mount.volume:.4f} mm^3")
