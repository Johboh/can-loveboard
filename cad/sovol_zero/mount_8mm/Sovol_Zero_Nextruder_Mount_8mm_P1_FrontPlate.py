"""Sovol Zero -> Nextruder mount, 8 mm variant, P1 front plate.

Same carriage interface as the 5 mm P1 plate, but 8 mm thick with a 2 mm rear
relief step on the outboard edge so the plate clears the Sovol Zero gantry.
The bolt pattern is shifted +3 mm in X relative to the 5 mm variant.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Make the repository root importable when this file is run directly.
_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import (
    Box,
    BuildLine,
    BuildPart,
    BuildSketch,
    Circle,
    Cylinder,
    Line,
    Locations,
    Mode,
    Plane,
    ThreePointArc,
    extrude,
    make_face,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
PLATE_THICKNESS: float = 8.0
COUNTERBORE_DEPTH: float = 3.2
COUNTERBORE_START_Z: float = PLATE_THICKNESS - COUNTERBORE_DEPTH
RELIEF_DEPTH: float = 2.0
RELIEF_X: float = 52.75

M3_HOLE_DIAMETER: float = 3.40
M3_COUNTERBORE_DIAMETER: float = 6.00
SIDE_HOLE_DIAMETER: float = 2.50
SIDE_HOLE_DEPTH: float = 5.50
SIDE_HOLE_Z: float = 4.0

# Outer profile.  Lines and tangent arcs are listed in boundary order.
OUTLINE_LINES: tuple[tuple[tuple[float, float], tuple[float, float]], ...] = (
    ((10.5, 32.95), (10.5, 2.0)),
    ((12.5, 0.0), (59.5, 0.0)),
    ((61.5, 2.0), (61.5, 41.93)),
    ((59.5, 43.93), (18.5, 43.93)),
    ((18.5, 43.93), (18.5, 46.45)),
    ((16.5, 48.45), (2.0, 48.45)),
    ((0.0, 46.45), (0.0, 38.45)),
    ((2.0, 36.45), (7.5, 36.45)),
    ((7.5, 36.45), (7.5, 36.414101615)),
)

OUTLINE_ARCS: tuple[
    tuple[tuple[float, float], tuple[float, float], tuple[float, float]], ...
] = (
    ((10.5, 2.0), (11.08578644, 0.58578644), (12.5, 0.0)),       # r2 lower-left
    ((59.5, 0.0), (60.91421356, 0.58578644), (61.5, 2.0)),       # r2 lower-right
    ((61.5, 41.93), (60.91421356, 43.34421356), (59.5, 43.93)),  # r2 upper-right
    ((18.5, 46.45), (17.91421356, 47.86421356), (16.5, 48.45)),  # r2 tab right
    ((2.0, 48.45), (0.58578644, 47.86421356), (0.0, 46.45)),     # r2 tab left
    ((0.0, 38.45), (0.58578644, 37.03578644), (2.0, 36.45)),     # r2 tab bottom
    ((7.5, 36.414101615), (9.645751311, 35.241287847), (10.5, 32.95)),  # r3.5
)

# (x, y, diameter)
THROUGH_HOLES: tuple[tuple[float, float, float], ...] = (
    (25.0, 8.95, 2.50),
    (41.0, 24.95, 2.50),
    (57.0, 8.95, 2.50),
    (58.2, 28.95, 2.50),
    (58.2, 16.95, 2.50),
    (4.26, 44.90, 2.50),
    (13.76, 44.87, 2.50),
)

# (x, y) of the four M3 counterbored holes.
COUNTERBORED_HOLES: tuple[tuple[float, float], ...] = (
    (48.75, 35.45),
    (48.75, 25.25),
    (48.75, 18.65),
    (48.75, 8.95),
)

# (x, y_start, y_end)
SIDE_HOLES: tuple[tuple[float, float, float], ...] = (
    (22.2, 0.0, 5.5),
    (44.2, 0.0, 5.5),
    (22.2, 38.43, 43.93),
    (44.2, 38.43, 43.93),
)

PART_NAME = "Sovol_Zero_Nextruder_Mount_8mm_P1_FrontPlate"


def build_plate():
    with BuildPart() as part:
        with BuildSketch(Plane.XY):
            with BuildLine():
                for start, end in OUTLINE_LINES:
                    Line(start, end)
                for start, mid, end in OUTLINE_ARCS:
                    ThreePointArc(start, mid, end)
            make_face()
            for x, y, diameter in THROUGH_HOLES:
                with Locations((x, y)):
                    Circle(diameter / 2, mode=Mode.SUBTRACT)
        extrude(amount=PLATE_THICKNESS)

        # 2 mm rear relief on the outboard edge.
        with Locations(((RELIEF_X + 61.5) / 2, 43.93 / 2, RELIEF_DEPTH / 2)):
            Box(61.5 - RELIEF_X, 43.93, RELIEF_DEPTH, mode=Mode.SUBTRACT)

        for x, y in COUNTERBORED_HOLES:
            with Locations((x, y, COUNTERBORE_START_Z / 2)):
                Cylinder(M3_HOLE_DIAMETER / 2, COUNTERBORE_START_Z,
                         mode=Mode.SUBTRACT)
            with Locations((x, y, PLATE_THICKNESS - COUNTERBORE_DEPTH / 2)):
                Cylinder(M3_COUNTERBORE_DIAMETER / 2, COUNTERBORE_DEPTH,
                         mode=Mode.SUBTRACT)

        for x, y0, y1 in SIDE_HOLES:
            with Locations((x, (y0 + y1) / 2, SIDE_HOLE_Z)):
                Cylinder(SIDE_HOLE_DIAMETER / 2, y1 - y0, rotation=(90, 0, 0),
                         mode=Mode.SUBTRACT)
    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    plate = build_plate()
    export_part(plate, PART_NAME, here, color=PART_COLORS["blue"])
    print(f"{PART_NAME}: volume={plate.volume:.4f} mm^3")
