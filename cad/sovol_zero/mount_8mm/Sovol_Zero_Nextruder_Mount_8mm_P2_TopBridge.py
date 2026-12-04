"""Sovol Zero -> Nextruder mount, 8 mm variant, P2 top bridge.

The 8 mm bridge is 1.5 mm narrower in Y than the 5 mm bridge, uses the 8 mm
bolt pattern (y = 5.9 / 20.9) and has deeper M3 counterbores.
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
    BuildPart,
    Cylinder,
    Locations,
    Mode,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
PLATE_LENGTH: float = 43.93
PLATE_WIDTH: float = 23.40
PLATE_THICKNESS: float = 8.0
COUNTERBORE_DEPTH: float = 3.2
COUNTERBORE_START_Z: float = PLATE_THICKNESS - COUNTERBORE_DEPTH

M3_HOLE_DIAMETER: float = 3.40
M3_COUNTERBORE_DIAMETER: float = 6.00
SIDE_HOLE_DIAMETER: float = 2.50
SIDE_HOLE_DEPTH: float = 6.0
SIDE_HOLE_Z: float = 4.0

# (x, y) of the four M3 counterbored holes.  The y=20.9 pair opens through the
# rear edge because 20.9 + 3.0 > 23.4.
COUNTERBORED_HOLES: tuple[tuple[float, float], ...] = (
    (13.96, 5.90),
    (13.96, 20.90),
    (29.96, 5.90),
    (29.96, 20.90),
)

SIDE_HOLE_X: tuple[float, ...] = (8.48, 18.68, 25.28, 34.98)

PART_NAME = "Sovol_Zero_Nextruder_Mount_8mm_P2_TopBridge"


def build_bridge():
    with BuildPart() as part:
        with Locations((PLATE_LENGTH / 2, PLATE_WIDTH / 2, PLATE_THICKNESS / 2)):
            Box(PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)

        for x, y in COUNTERBORED_HOLES:
            with Locations((x, y, COUNTERBORE_START_Z / 2)):
                Cylinder(M3_HOLE_DIAMETER / 2, COUNTERBORE_START_Z,
                         mode=Mode.SUBTRACT)
            with Locations((x, y, PLATE_THICKNESS - COUNTERBORE_DEPTH / 2)):
                Cylinder(M3_COUNTERBORE_DIAMETER / 2, COUNTERBORE_DEPTH,
                         mode=Mode.SUBTRACT)

        for x in SIDE_HOLE_X:
            with Locations((x, SIDE_HOLE_DEPTH / 2, SIDE_HOLE_Z)):
                Cylinder(SIDE_HOLE_DIAMETER / 2, SIDE_HOLE_DEPTH,
                         rotation=(90, 0, 0), mode=Mode.SUBTRACT)
    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    bridge = build_bridge()
    export_part(bridge, PART_NAME, here, color=PART_COLORS["orange"])
    print(f"{PART_NAME}: volume={bridge.volume:.4f} mm^3")
