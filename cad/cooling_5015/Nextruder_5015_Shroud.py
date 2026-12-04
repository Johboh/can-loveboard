"""Nextruder 5015 part-cooling shroud (left / original variant).

A 5015 blower plenum feeding two hollow front prongs.  The solid is a CSG
recipe: an outer shell built from the base wedge, the rising tower, the two
front prongs and the mounting ear, minus the internal plenum, the prong
channels, the two part-cooling outlets, the fan-saddle cutout and the ear
hole.  Coordinates match the legacy STEP.

All dimensions are in millimetres.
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
    insert,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
BASE_TOP: float = 12.5
BASE_FRONT: float = -10.18
BASE_BACK: float = -33.48
BASE_LEFT: float = -23.1
BASE_RIGHT: float = 20.0
BOTTOM_BREAK_Y: float = -16.68
BOTTOM_BREAK_Z: float = 0.0

TOWER_LEFT: float = -23.1
TOWER_RIGHT: float = -7.5
TOWER_FRONT: float = -15.63
TOWER_BACK: float = -33.48
TOWER_TOP: float = 66.0
TOWER_SLANT_TOP: tuple[float, float] = (0.1, 62.0)

WALL: float = 1.6
CAVITY_FLOOR: float = 1.6
CAVITY_LEFT: float = -21.5
CAVITY_RIGHT: float = -9.1
CAVITY_BACK: float = -31.88
CAVITY_FRONT: float = -17.18
CAVITY_TOP: float = 61.8
CAVITY_SLANT_START_Z: float = 48.0
CAVITY_SLANT_TOP: tuple[float, float] = (-1.805714286, 61.8)
FRONT_STEP_Z: float = 53.5
FRONT_STEP_Y: float = -17.38

TOP_OPENING = (-21.75, -1.25, -32.43, -17.38)
FAN_SADDLE_RADIUS: float = 25.9
FAN_SADDLE_CENTER = (3.15, -24.905, 87.65)
FAN_SADDLE_LENGTH: float = 15.05

PRONG_X = ((-20.0, -9.0), (9.0, 20.0))
PRONG_FRONT: float = 2.82
PRONG_TOP: float = 7.5
CHANNEL_X = ((-18.3, -10.3), (10.3, 18.3))
CHANNEL_FRONT: float = 1.52
CHANNEL_BACK: float = -12.370140845
CHANNEL_FLOOR: float = 1.6
CHANNEL_TOP: float = 5.9

OUTLET_Y = (-5.68, 1.52)
OUTLET_LEFT = (
    (-9.0, 0.0),
    (-9.0, 2.642857143),
    (-10.3, 3.385714286),
    (-12.425, 1.6),
    (-9.625, 0.0),
)
OUTLET_RIGHT = tuple((-x, z) for x, z in OUTLET_LEFT)

EAR_X = (-7.5, -1.0)
EAR_Y = (-17.18, -15.63)
EAR_Z = (22.0, 30.0)
EAR_HOLE_RADIUS: float = 1.7
EAR_HOLE_CENTER = (-4.0, -16.405, 26.0)

# Base plenum: floor ramps and ceiling ramps (Y, Z) pairs.
PLENUM_FLOOR = ((-16.18, 1.6), (-28.18, 8.7), (-31.48, 12.4))
PLENUM_CEILING = ((-11.88, 5.3), (-17.68, 12.4), (-31.48, 12.4))
PLENUM_FRONT_CENTRAL: float = -11.88
PLENUM_FRONT_SIDE: float = -12.370140845
PLENUM_SIDE_X: float = 18.3
PLENUM_INNER_X: float = 10.3

PART_NAME = "Nextruder_5015_Shroud"


def _box(
    x_range: tuple[float, float],
    y_range: tuple[float, float],
    z_range: tuple[float, float],
    mode: Mode = Mode.ADD,
) -> None:
    xmin, xmax = x_range
    ymin, ymax = y_range
    zmin, zmax = z_range
    with Locations(((xmin + xmax) / 2, (ymin + ymax) / 2, (zmin + zmax) / 2)):
        Box(xmax - xmin, ymax - ymin, zmax - zmin, mode=mode)


def _xz_plane(y_max: float) -> Plane:
    """Plane whose sketch (u, v) maps to world (X, Z), extruding towards -Y."""

    return Plane(origin=(0, y_max, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))


def _yz_plane(x_min: float) -> Plane:
    """Plane whose sketch (u, v) maps to world (Y, Z), extruding towards +X."""

    return Plane(origin=(x_min, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))


def _prism_xz(
    points: tuple[tuple[float, float], ...],
    y_range: tuple[float, float],
):
    """Build an XZ profile extruded through *y_range* as a standalone solid."""

    ymin, ymax = y_range
    with BuildPart() as prism:
        with BuildSketch(_xz_plane(ymax)):
            Polygon(*points, align=None)
        extrude(amount=ymax - ymin)
    return prism.part


def _prism_yz(
    points: tuple[tuple[float, float], ...],
    x_range: tuple[float, float],
):
    """Build a YZ profile extruded through *x_range* as a standalone solid."""

    xmin, xmax = x_range
    with BuildPart() as prism:
        with BuildSketch(_yz_plane(xmin)):
            Polygon(*points, align=None)
        extrude(amount=xmax - xmin)
    return prism.part


def build_shroud():
    with BuildPart() as part:
        # ------------------------------------------------------------------
        # Outer shell
        # ------------------------------------------------------------------
        _box((BASE_LEFT, BASE_RIGHT), (BASE_BACK, BASE_FRONT), (0.0, BASE_TOP))

        # Slanted underside of the rear manifold.
        insert(
            _prism_yz(
                (
                    (BOTTOM_BREAK_Y, BOTTOM_BREAK_Z),
                    (BASE_BACK, BASE_TOP),
                    (BASE_BACK, BOTTOM_BREAK_Z),
                ),
                (TOWER_RIGHT, BASE_RIGHT),
            ),
            mode=Mode.SUBTRACT,
        )

        # Sloped roof between the tower and the prongs.
        insert(
            _prism_yz(
                ((-15.63, BASE_TOP), (-11.68, 8.151376147), (-11.68, BASE_TOP)),
                (-8.5, 8.5),
            ),
            mode=Mode.SUBTRACT,
        )
        insert(
            _prism_yz(
                ((-15.63, BASE_TOP), (BASE_FRONT, PRONG_TOP), (BASE_FRONT, BASE_TOP)),
                (-20.0, -8.5),
            ),
            mode=Mode.SUBTRACT,
        )
        insert(
            _prism_yz(
                ((-15.63, BASE_TOP), (BASE_FRONT, PRONG_TOP), (BASE_FRONT, BASE_TOP)),
                (8.5, 20.0),
            ),
            mode=Mode.SUBTRACT,
        )
        insert(
            _prism_yz(
                ((-15.63, BASE_TOP), (BASE_FRONT, 6.5), (BASE_FRONT, BASE_TOP)),
                (BASE_LEFT, -20.0),
            ),
            mode=Mode.SUBTRACT,
        )

        # The central block stops at the plenum front wall.
        _box((-9.0, 9.0), (-11.68, BASE_FRONT), (0.0, BASE_TOP), Mode.SUBTRACT)

        # Rising tower, with the front-right chamfer.
        insert(
            _prism_xz(
                (
                    (TOWER_LEFT, BASE_TOP),
                    (TOWER_RIGHT, BASE_TOP),
                    (TOWER_RIGHT, 47.5),
                    TOWER_SLANT_TOP,
                    (TOWER_SLANT_TOP[0], TOWER_TOP),
                    (TOWER_LEFT, TOWER_TOP),
                ),
                (TOWER_BACK, TOWER_FRONT),
            )
        )

        # The front wall stops at Z53.5; above that the tower is open at the front.
        _box(
            (TOWER_LEFT, TOWER_SLANT_TOP[0]),
            (FRONT_STEP_Y, TOWER_FRONT),
            (FRONT_STEP_Z, TOWER_TOP + 1.0),
            Mode.SUBTRACT,
        )

        # Mounting ear on the front-right corner.
        _box(EAR_X, EAR_Y, EAR_Z)

        # Hollow front prongs.
        for x_range in PRONG_X:
            _box(x_range, (BASE_FRONT, PRONG_FRONT), (0.0, PRONG_TOP))

        # ------------------------------------------------------------------
        # Tower cavity and fan saddle
        # ------------------------------------------------------------------
        insert(
            _prism_xz(
                (
                    (CAVITY_LEFT, CAVITY_FLOOR),
                    (CAVITY_RIGHT, CAVITY_FLOOR),
                    (CAVITY_RIGHT, CAVITY_SLANT_START_Z),
                    (CAVITY_LEFT, CAVITY_SLANT_START_Z),
                ),
                (CAVITY_BACK, CAVITY_FRONT),
            ),
            mode=Mode.SUBTRACT,
        )
        insert(
            _prism_xz(
                (
                    (CAVITY_LEFT, CAVITY_SLANT_START_Z),
                    (CAVITY_RIGHT, CAVITY_SLANT_START_Z),
                    (-6.192857143, FRONT_STEP_Z),
                    (CAVITY_LEFT, FRONT_STEP_Z),
                ),
                (CAVITY_BACK, CAVITY_FRONT),
            ),
            mode=Mode.SUBTRACT,
        )
        insert(
            _prism_xz(
                (
                    (CAVITY_LEFT, FRONT_STEP_Z),
                    (-6.192857143, FRONT_STEP_Z),
                    CAVITY_SLANT_TOP,
                    (CAVITY_LEFT, CAVITY_TOP),
                ),
                (CAVITY_BACK, FRONT_STEP_Y),
            ),
            mode=Mode.SUBTRACT,
        )
        _box(
            (TOP_OPENING[0], TOP_OPENING[1]),
            (TOP_OPENING[2], TOP_OPENING[3]),
            (CAVITY_TOP, TOWER_TOP + 1.0),
            Mode.SUBTRACT,
        )

        with Locations(FAN_SADDLE_CENTER):
            Cylinder(
                FAN_SADDLE_RADIUS,
                FAN_SADDLE_LENGTH,
                rotation=(90, 0, 0),
                mode=Mode.SUBTRACT,
            )

        # ------------------------------------------------------------------
        # Base plenum
        # ------------------------------------------------------------------
        floor_front, floor_mid, floor_back = PLENUM_FLOOR
        ceil_front, ceil_mid, ceil_back = PLENUM_CEILING

        insert(
            _prism_yz(
                (
                    (PLENUM_FRONT_CENTRAL, floor_front[1]),
                    (PLENUM_FRONT_CENTRAL, ceil_front[1]),
                    ceil_mid,
                    ceil_back,
                    floor_back,
                    floor_mid,
                    floor_front,
                ),
                (-PLENUM_INNER_X, PLENUM_INNER_X),
            ),
            mode=Mode.SUBTRACT,
        )
        for x_range in ((-PLENUM_SIDE_X, -PLENUM_INNER_X), (PLENUM_INNER_X, PLENUM_SIDE_X)):
            insert(
                _prism_yz(
                    (
                        (PLENUM_FRONT_SIDE, floor_front[1]),
                        (PLENUM_FRONT_SIDE, 5.9),
                        ceil_mid,
                        ceil_back,
                        floor_back,
                        floor_mid,
                        floor_front,
                    ),
                    x_range,
                ),
                mode=Mode.SUBTRACT,
            )

        # Hollow prong channels, open into the plenum.
        for x_range in CHANNEL_X:
            _box(
                x_range,
                (CHANNEL_BACK, CHANNEL_FRONT),
                (CHANNEL_FLOOR, CHANNEL_TOP),
                Mode.SUBTRACT,
            )

        # Part-cooling outlets at the inner-front corner of each prong.
        for points in (OUTLET_LEFT, OUTLET_RIGHT):
            insert(_prism_xz(points, OUTLET_Y), mode=Mode.SUBTRACT)

        # Ear hole.
        with Locations(EAR_HOLE_CENTER):
            Cylinder(
                EAR_HOLE_RADIUS,
                EAR_Y[1] - EAR_Y[0],
                rotation=(90, 0, 0),
                mode=Mode.SUBTRACT,
            )

    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    shroud = build_shroud()
    export_part(shroud, PART_NAME, here, color=PART_COLORS["orange"])
    print(f"{PART_NAME}: volume={shroud.volume:.4f} mm^3")
