"""Nextruder 5015 part-cooling mount (right / mirrored variant).

A 5 mm plate with a large fan window, a long 5015 mounting arm, two keyhole
towers and two hex-counterbored M3 holes.  Coordinates match the legacy STEP.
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
    BuildSketch,
    Cylinder,
    Locations,
    Mode,
    Plane,
    RegularPolygon,
    extrude,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
BASE_THICKNESS: float = 5.0
TOWER_HEIGHT: float = 14.5
TOWER_COUNTERBORE_RADIUS: float = 3.10
TOWER_HOLE_RADIUS: float = 1.70
TOWER_HOLE_Z: float = 11.50
ARM_HOLE_RADIUS: float = 1.70
ARM_HOLE_X: float = 25.50
ARM_HOLE_Z: float = 2.50
HEX_RADIUS: float = 3.25
HEX_DEPTH: float = 2.40
HEX_HOLE_RADIUS: float = 1.70

# (xmin, xmax, ymin, ymax, zmin, zmax)
BASE_BOXES: tuple[tuple[float, float, float, float, float, float], ...] = (
    (0.5, 43.0, 15.7, 21.7, 0.0, 5.0),   # arm
    (43.0, 88.0, 0.7, 52.7, 0.0, 5.0),   # main frame
    (34.5, 46.5, 0.0, 11.7, 0.0, 5.0),   # lower ear
)

# (xmin, xmax, ymin, ymax, zmin, zmax)
TOWERS: tuple[tuple[float, float, float, float, float, float], ...] = (
    (0.0, 8.0, 18.7, 22.75, 0.0, TOWER_HEIGHT),
    (32.0, 40.0, 18.7, 22.75, 0.0, TOWER_HEIGHT),
)

WINDOW = (51.5, 79.5, 10.7, 42.7)
HEX_POCKETS: tuple[tuple[float, float], ...] = ((83.0, 48.2), (40.5, 5.7))

PART_NAME = "Nextruder_5015_Right_Mount"


def _center(box: tuple[float, float, float, float, float, float]) -> tuple[float, float, float]:
    xmin, xmax, ymin, ymax, zmin, zmax = box
    return ((xmin + xmax) / 2, (ymin + ymax) / 2, (zmin + zmax) / 2)


def _size(box: tuple[float, float, float, float, float, float]) -> tuple[float, float, float]:
    xmin, xmax, ymin, ymax, zmin, zmax = box
    return (xmax - xmin, ymax - ymin, zmax - zmin)


def build_mount():
    with BuildPart() as part:
        for box in BASE_BOXES + TOWERS:
            with Locations(_center(box)):
                Box(*_size(box))

        # Fan window through the frame.
        with Locations(_center((*WINDOW, 0.0, BASE_THICKNESS))):
            Box(WINDOW[1] - WINDOW[0], WINDOW[3] - WINDOW[2], BASE_THICKNESS,
                mode=Mode.SUBTRACT)

        # Through-hole in the 5015 mounting arm.
        with Locations((ARM_HOLE_X, (15.7 + 21.7) / 2, ARM_HOLE_Z)):
            Cylinder(ARM_HOLE_RADIUS, 21.7 - 15.7, rotation=(90, 0, 0),
                     mode=Mode.SUBTRACT)

        # Hex-counterbored M3 holes.
        for x, y in HEX_POCKETS:
            with BuildSketch(Plane.XY.offset(BASE_THICKNESS - HEX_DEPTH)):
                with Locations((x, y)):
                    RegularPolygon(HEX_RADIUS, 6)
            extrude(amount=HEX_DEPTH, mode=Mode.SUBTRACT)
            with Locations((x, y, BASE_THICKNESS / 2)):
                Cylinder(HEX_HOLE_RADIUS, BASE_THICKNESS, mode=Mode.SUBTRACT)

        # Keyhole towers: r3.1 counterbore from the front, r1.7 through the back.
        for xmin, xmax, ymin, ymax, _, _ in TOWERS:
            x = (xmin + xmax) / 2
            with Locations((x, (ymin + 21.3) / 2, TOWER_HOLE_Z)):
                Cylinder(TOWER_COUNTERBORE_RADIUS, 21.3 - ymin, rotation=(90, 0, 0),
                         mode=Mode.SUBTRACT)
            with Locations((x, (ymin + ymax) / 2, TOWER_HOLE_Z)):
                Cylinder(TOWER_HOLE_RADIUS, ymax - ymin, rotation=(90, 0, 0),
                         mode=Mode.SUBTRACT)
    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    mount = build_mount()
    export_part(mount, PART_NAME, here, color=PART_COLORS["teal"])
    print(f"{PART_NAME}: volume={mount.volume:.4f} mm^3")
