"""Sovol Zero -> Nextruder mount, 5 mm variant, P2 top bridge.

A 43.93 x 24.9 x 5 mm bridge plate that ties the two P1 front plates together
on top of the Sovol Zero X carriage.  The rear counterbores break through the
back edge, exactly as in the legacy STEP file.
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
PLATE_WIDTH: float = 24.90
PLATE_THICKNESS: float = 5.0
COUNTERBORE_DEPTH: float = 2.0
COUNTERBORE_START_Z: float = PLATE_THICKNESS - COUNTERBORE_DEPTH

M3_HOLE_DIAMETER: float = 3.40
M3_COUNTERBORE_DIAMETER: float = 5.80
SIDE_HOLE_DIAMETER: float = 2.50
SIDE_HOLE_DEPTH: float = 6.0
SIDE_HOLE_Z: float = 2.50

# (x, y) of the four M3 counterbored holes.  The y=22.4 pair opens through the
# rear edge because 22.4 + 2.9 > 24.9.
COUNTERBORED_HOLES: tuple[tuple[float, float], ...] = (
    (13.96, 7.40),
    (13.96, 22.40),
    (29.96, 7.40),
    (29.96, 22.40),
)

# x positions of the four M2.5 blind holes drilled from the front edge.
SIDE_HOLE_X: tuple[float, ...] = (8.48, 18.68, 25.28, 34.98)

PART_NAME = "Sovol_Zero_Nextruder_Mount_5mm_P2_TopBridge"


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
