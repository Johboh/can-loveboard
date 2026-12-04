"""Nextruder 5015 part-cooling shroud (right / mirrored variant).

A 5015 blower plenum with a rising tower and two downward-angled nozzle
outlets.  The solid is a CSG recipe: an outer shell built from boxes, a wedge
and a boss, minus the internal duct cavities, outlet prisms and the fan-saddle
cutout.  Coordinates match the legacy STEP.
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
    Polygon,
    extrude,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
BASE_THICKNESS: float = 11.5
TOWER_HEIGHT: float = 63.5
PLENUM_FLOOR: float = 1.6
PLENUM_CEILING: float = 9.9
PLENUM_SIDE: float = 1.6
TOWER_PLENUM_FLOOR: float = 1.6
TOWER_PLENUM_TOP: float = 53.5
BOSS_HOLE_RADIUS: float = 1.2
BOSS_HOLE_LENGTH: float = 6.0
FAN_SADDLE_RADIUS: float = 25.9
FAN_SADDLE_WIDTH: float = 15.5
FAN_SLOT_WIDTH: float = 15.5
FAN_SLOT_DEPTH: float = 20.25
FAN_SLOT_HEIGHT: float = 6.01
FAN_SLOT_Z: float = 60.495

# (xmin, xmax, ymin, ymax, zmin, zmax)
BASE_BOXES: tuple[tuple[float, float, float, float, float, float], ...] = (
    (0.0, 9.0, 0.0, 27.5, 0.0, BASE_THICKNESS),    # left fan inlet block
    (9.0, 27.0, 0.0, 12.0, 0.0, BASE_THICKNESS),   # outlet saddle block
    (27.0, 60.0, 0.0, 39.0, 0.0, BASE_THICKNESS),  # main plenum block
)
TOWER_BOX = (51.0, 60.0, 13.0, 39.0, BASE_THICKNESS, TOWER_HEIGHT)
BOSS_BOX = (51.0, 56.0, 8.0, 13.0, 42.5, 52.5)

# XZ polygon extruded through Y13..39.
WEDGE_POINTS: tuple[tuple[float, float], ...] = (
    (60.0, 51.0),
    (72.6, 57.5),
    (72.6, 63.5),
    (60.0, 63.5),
)
WEDGE_Y = (13.0, 39.0)

# Internal plenum cavities: (xmin, xmax, ymin, ymax, zmin, zmax)
PLENUM_BOXES: tuple[tuple[float, float, float, float, float, float], ...] = (
    (PLENUM_SIDE, 7.4, PLENUM_SIDE, 25.9, PLENUM_FLOOR, PLENUM_CEILING),
    (7.4, 28.6, PLENUM_SIDE, 10.4, PLENUM_FLOOR, PLENUM_CEILING),
    (28.6, 58.4, PLENUM_SIDE, 37.4, PLENUM_FLOOR, PLENUM_CEILING),
)

# XZ polygon extruded through Y14.6..37.4.
TOWER_PLENUM_POINTS: tuple[tuple[float, float], ...] = (
    (52.6, TOWER_PLENUM_FLOOR),
    (52.6, TOWER_PLENUM_TOP),
    (55.75, 57.55),
    (70.85, 57.55),
    (58.4, 50.5),
    (58.4, TOWER_PLENUM_FLOOR),
)
TOWER_PLENUM_Y = (14.6, 37.4)

# Downward-angled outlet prisms, extruded through Y19..25.8 / Y19..29.
OUTLET_1_POINTS: tuple[tuple[float, float], ...] = (
    (7.34, 1.6),
    (9.0, 61 / 90),
    (9.0, 77 / 18),
    (7.4, 31 / 6),
)
OUTLET_1_Y = (19.0, 25.8)
OUTLET_2_POINTS: tuple[tuple[float, float], ...] = (
    (27.0, 37 / 30),
    (28.6, 191 / 90),
    (28.6, 103 / 18),
    (27.0, 29 / 6),
)
OUTLET_2_Y = (19.0, 29.0)

BOSS_HOLE_CENTER = (53.5, 11.0, 47.5)
FAN_SLOT_CENTER = (63.5, 28.875, FAN_SLOT_Z)
FAN_SADDLE_CENTER = (63.5, 13.35, 83.15)

PART_NAME = "Nextruder_5015_Right_Shroud"


def _center(box: tuple[float, float, float, float, float, float]) -> tuple[float, float, float]:
    xmin, xmax, ymin, ymax, zmin, zmax = box
    return ((xmin + xmax) / 2, (ymin + ymax) / 2, (zmin + zmax) / 2)


def _size(box: tuple[float, float, float, float, float, float]) -> tuple[float, float, float]:
    xmin, xmax, ymin, ymax, zmin, zmax = box
    return (xmax - xmin, ymax - ymin, zmax - zmin)


def _xz_plane(y_max: float) -> Plane:
    """Plane whose sketch (u, v) maps to world (X, Z), extruding towards -Y."""

    return Plane(origin=(0, y_max, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))


def build_shroud():
    with BuildPart() as part:
        # Outer shell.
        for box in BASE_BOXES + (TOWER_BOX, BOSS_BOX):
            with Locations(_center(box)):
                Box(*_size(box))

        # Rising tower wedge behind the fan saddle.
        with BuildSketch(_xz_plane(WEDGE_Y[1])):
            Polygon(*WEDGE_POINTS, align=None)
        extrude(amount=WEDGE_Y[1] - WEDGE_Y[0])

        # Plenum cavities.
        for box in PLENUM_BOXES:
            with Locations(_center(box)):
                Box(*_size(box), mode=Mode.SUBTRACT)

        with BuildSketch(_xz_plane(TOWER_PLENUM_Y[1])):
            Polygon(*TOWER_PLENUM_POINTS, align=None)
        extrude(amount=TOWER_PLENUM_Y[1] - TOWER_PLENUM_Y[0], mode=Mode.SUBTRACT)

        # Downward-angled nozzle outlets.
        for points, y_range in (
            (OUTLET_1_POINTS, OUTLET_1_Y),
            (OUTLET_2_POINTS, OUTLET_2_Y),
        ):
            with BuildSketch(_xz_plane(y_range[1])):
                Polygon(*points, align=None)
            extrude(amount=y_range[1] - y_range[0], mode=Mode.SUBTRACT)

        # Boss through-hole.
        with Locations(BOSS_HOLE_CENTER):
            Cylinder(BOSS_HOLE_RADIUS, BOSS_HOLE_LENGTH, rotation=(90, 0, 0),
                     mode=Mode.SUBTRACT)

        # Fan-saddle slot and cylindrical relief.
        with Locations(FAN_SLOT_CENTER):
            Box(FAN_SLOT_WIDTH, FAN_SLOT_DEPTH, FAN_SLOT_HEIGHT, mode=Mode.SUBTRACT)
        with Locations(FAN_SADDLE_CENTER):
            Cylinder(FAN_SADDLE_RADIUS, FAN_SADDLE_WIDTH, rotation=(0, 90, 0),
                     mode=Mode.SUBTRACT)
    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    shroud = build_shroud()
    export_part(shroud, PART_NAME, here, color=PART_COLORS["purple"])
    print(f"{PART_NAME}: volume={shroud.volume:.4f} mm^3")
