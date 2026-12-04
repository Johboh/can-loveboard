"""Sovol Zero -> Nextruder mount, 5 mm variant, P1 front plate.

The plate is the vertical carriage interface.  Its lower-left cut-out and
rounded tab match the Nextruder 5015 mount envelope; the right-hand pattern is
the Sovol Zero X-carriage bolt pattern.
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
PLATE_THICKNESS: float = 5.0
COUNTERBORE_DEPTH: float = 2.0
M3_HOLE_DIAMETER: float = 3.40
M3_COUNTERBORE_DIAMETER: float = 5.80
SIDE_HOLE_DIAMETER: float = 2.50
SIDE_HOLE_DEPTH: float = 5.50
SIDE_HOLE_Z: float = 2.50

# Outer profile.  Lines and tangent arcs are listed in boundary order.
# The lower-left ear extends to local Y = 56.00 (world X = 11.45) to support
# both the front-mounted stock Sovol X-endstop (shifted 4.0 mm left) and the
# compact 12.6 x 6.5 mm M2 lever microswitch.
OUTLINE_LINES: tuple[tuple[tuple[float, float], tuple[float, float]], ...] = (
    ((10.5, 32.95), (10.5, 2.0)),
    ((12.5, 0.0), (56.5, 0.0)),
    ((58.5, 2.0), (58.5, 41.93)),
    ((56.5, 43.93), (18.5, 43.93)),
    ((18.5, 43.93), (18.5, 54.00)),
    ((16.5, 56.00), (2.0, 56.00)),
    ((0.0, 54.00), (0.0, 38.45)),
    ((2.0, 36.45), (7.5, 36.45)),
    ((7.5, 36.45), (7.5, 36.414101615)),
)

OUTLINE_ARCS: tuple[
    tuple[tuple[float, float], tuple[float, float], tuple[float, float]], ...
] = (
    ((10.5, 2.0), (11.08578644, 0.58578644), (12.5, 0.0)),       # r2 lower-left
    ((56.5, 0.0), (57.91421356, 0.58578644), (58.5, 2.0)),       # r2 lower-right
    ((58.5, 41.93), (57.91421356, 43.34421356), (56.5, 43.93)),  # r2 upper-right
    ((18.5, 54.00), (17.91421356, 55.41421356), (16.5, 56.00)),  # r2 tab right
    ((2.0, 56.00), (0.58578644, 55.41421356), (0.0, 54.00)),     # r2 tab left
    ((0.0, 38.45), (0.58578644, 37.03578644), (2.0, 36.45)),     # r2 tab bottom
    ((7.5, 36.414101615), (9.645751311, 35.241287847), (10.5, 32.95)),  # r3.5 relief
)

# (x, y, diameter)
# - 3x Nextruder standoff holes: Ø3.40 mm M3 clearance (rear-bolted 10 mm F-F).
# - 2x CXL LoveBoard mount holes: Ø2.50 mm M3 tap pilots.
# - 2x stock Sovol X-endstop holes (front-mounted, shifted 4.0 mm left): Ø2.50 mm M3 tap pilots.
# - 2x compact 12.6 x 6.5 mm microswitch holes (6.5 mm pitch): Ø2.20 mm M2 clearance (+ rear M2 nuts).
THROUGH_HOLES: tuple[tuple[float, float, float], ...] = (
    (38.0, 24.95, 3.40),   # Nextruder standoff #1 (center-left, rear-bolted M3)
    (22.0, 8.95, 3.40),    # Nextruder standoff #2 (bottom-right, rear-bolted M3)
    (55.2, 28.95, 2.50),   # CXL LoveBoard mount hole #1 (tapped M3)
    (55.2, 16.95, 2.50),   # CXL LoveBoard mount hole #2 (tapped M3)
    (54.0, 8.95, 3.40),    # Nextruder standoff #3 (top-right, rear-bolted M3)
    (4.26, 48.90, 2.50),   # Stock X-limit switch hole #1 (front-mounted, tapped M3)
    (13.76, 48.87, 2.50),  # Stock X-limit switch hole #2 (front-mounted, tapped M3)
    (5.75, 52.95, 2.20),   # Compact microswitch hole #1 (front-mounted, M2 + nut)
    (12.25, 52.95, 2.20),  # Compact microswitch hole #2 (front-mounted, M2 + nut)
)

# (x, y) of the four M3 counterbored holes.
COUNTERBORED_HOLES: tuple[tuple[float, float], ...] = (
    (47.25, 35.45),
    (47.25, 25.25),
    (47.25, 18.65),
    (47.25, 8.95),
)

# (x, y_start, y_end)
SIDE_HOLES: tuple[tuple[float, float, float], ...] = (
    (22.2, 0.0, 5.5),
    (44.2, 0.0, 5.5),
    (22.2, 38.43, 43.93),
    (44.2, 38.43, 43.93),
)

PART_NAME = "Sovol_Zero_Nextruder_Mount_5mm_P1_FrontPlate"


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

        for x, y in COUNTERBORED_HOLES:
            with Locations((x, y, (PLATE_THICKNESS - COUNTERBORE_DEPTH) / 2)):
                Cylinder(M3_HOLE_DIAMETER / 2, PLATE_THICKNESS - COUNTERBORE_DEPTH,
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
