"""Nextruder 5015 part-cooling mount frame (Option A - low front-vertical).

Bolts rigidly to all four M3 corners of the Nextruder 40 mm heatsink fan
(32.0 x 32.0 mm pattern) with 8.49 mm counterbored standoffs (ISO 4762 M3x25
heads recess 0.4 mm flush below the 5015 blower plane), leaving a wide-open
4-sided perimeter intake (> 1350 mm^2) for the heatsink fan.

Includes two gusseted M3 ears for the 5015 blower and two bottom M3 mounting
ears (world X = 16.5 & 44.5, Y = 169.5) that rigidly bolt the 1-piece cooling
shroud to the mount frame so it cannot slip or sag.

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
# Transform: world_X = 42.50 - local_x, world_Y = 191.50 + local_y,
#            world_Z = 406.82 - local_z  (local Z = 0 is the 5015 seating face)
# ---------------------------------------------------------------------------
PLATE_THICKNESS: float = 3.00
STANDOFF_TOTAL_Z: float = 8.49     # world Z = 406.82 -> 398.33 (40 mm fan front)
STANDOFF_OD: float = 9.00          # 1.40 mm wall around Ø6.20 mm SHCS counterbore
M3_CLEARANCE_D: float = 3.40
M3_CBORE_D: float = 6.20           # fits ISO 4762 M3 SHCS (Ø5.5 mm head)
M3_CBORE_DEPTH: float = 3.40       # recesses 3.0 mm head 0.40 mm below Z=0 plane
M3_TAP_D: float = 2.90             # direct M3 thread in plastic (or rear M3 nut)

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

# 2x lower M3 shroud-retention ears (below the 5015 blower at world Y = 169.50):
# world (14.00, 169.50) -> (+28.50, -22.00)
# world (47.00, 169.50) -> (-4.50, -22.00)
SHROUD_BOLT_HOLES: tuple[tuple[float, float], ...] = (
    (28.50, -22.00),
    (-4.50, -22.00),
)
SHROUD_EAR_OD: float = 8.00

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
            # Bottom-left shroud retention ear gusseted to (+16, -16)
            with BuildSketch(Plane.XY, mode=Mode.PRIVATE) as ear3:
                with Locations((16.0, -16.0)):
                    Circle(4.5)
                with Locations(SHROUD_BOLT_HOLES[0]):
                    Circle(SHROUD_EAR_OD / 2)
            make_hull(ear3.sketch.edges())
            # Bottom-center-right shroud retention ear gusseted to (-4.5, -16.5)
            with BuildSketch(Plane.XY, mode=Mode.PRIVATE) as ear4:
                with Locations((-4.5, -16.5)):
                    Circle(4.0)
                with Locations(SHROUD_BOLT_HOLES[1]):
                    Circle(SHROUD_EAR_OD / 2)
            make_hull(ear4.sketch.edges())
            # Large central lightening / airflow cutout
            Circle(15.5, mode=Mode.SUBTRACT)
        extrude(amount=PLATE_THICKNESS)

        # 2. Four 8.49 mm standoffs to the 40 mm heatsink fan corners
        for hx, hy in FAN_HOLES:
            with Locations((hx, hy, STANDOFF_TOTAL_Z / 2)):
                Cylinder(STANDOFF_OD / 2, STANDOFF_TOTAL_Z)

        # 3. Drill 4x fan M3 clearance holes + front counterbores (Z = 0 -> 3.4)
        for hx, hy in FAN_HOLES:
            with Locations((hx, hy, STANDOFF_TOTAL_Z / 2)):
                Cylinder(M3_CLEARANCE_D / 2, STANDOFF_TOTAL_Z + 1.0, mode=Mode.SUBTRACT)
            with Locations((hx, hy, M3_CBORE_DEPTH / 2)):
                Cylinder(M3_CBORE_D / 2, M3_CBORE_DEPTH + 0.2, mode=Mode.SUBTRACT)

        # 4. Drill 2x blower M3 clearance holes & 2x shroud M3 retention holes
        for bx, by in BLOWER_HOLES:
            with Locations((bx, by, PLATE_THICKNESS / 2)):
                Cylinder(M3_CLEARANCE_D / 2, PLATE_THICKNESS + 1.0, mode=Mode.SUBTRACT)

        for sx, sy in SHROUD_BOLT_HOLES:
            with Locations((sx, sy, PLATE_THICKNESS / 2)):
                Cylinder(M3_TAP_D / 2, PLATE_THICKNESS + 1.0, mode=Mode.SUBTRACT)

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
