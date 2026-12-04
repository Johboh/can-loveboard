"""Prusa 5015 5 V blower reference model.

This is a purchased part, not a printable/CNC part.  It is modelled so the
5015 cooling assemblies can show the blower in place and so clearances can be
checked.  The source reproduces the legacy ``Prusa_5015_5V_Blower.step``
geometry: a 51.3 mm diameter scroll body with a front outlet duct, a 32 mm
inlet recess in the top face, two M2.5 mounting holes on a 42.5 mm square
pattern, and the separate rear mounting boss.

The part is modelled in its own frame: the fan axis is the local ``Z`` axis,
the bottom face is ``Z = 0`` and the outlet points towards ``-Y`` (with the
flat outlet face at ``Y = -25.65``).  In the left 5015 assembly it is placed
at ``(33.65, 240.15, 403.5)`` in Sovol Zero world coordinates, i.e. on the
mount plate with the outlet feeding the shroud tower.

All dimensions are in millimetres.
"""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import (
    Align,
    BuildPart,
    BuildSketch,
    Circle,
    Compound,
    Cylinder,
    Locations,
    Mode,
    Plane,
    Rectangle,
    extrude,
)

from cad.common import export_part

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
BODY_RADIUS: float = 25.65
BODY_HEIGHT: float = 15.0

# Front outlet duct: a rectangular protrusion whose front face is tangent to
# the scroll body.  The rectangle is unioned with the scroll circle.
OUTLET_X: tuple[float, float] = (-24.65, -4.65)
OUTLET_Y: tuple[float, float] = (-25.65, -7.0922)

# Recessed inlet in the top face.
INLET_RADIUS: float = 16.0
INLET_DEPTH: float = 4.0

# Mounting features.
SCREW_RADIUS: float = 2.25
BOSS_RADIUS: float = 4.3
# Screw B is the rounded front-right corner of the scroll body.
SCREW_B: tuple[float, float] = (21.35, -20.65)
# Screw A is the separate rear mounting boss.
SCREW_A: tuple[float, float] = (-21.15, 21.85)

PART_NAME = "Blower_5015"
COLOR = (0.55, 0.56, 0.58)


def build_blower() -> Compound:
    """Return the blower as the scroll body plus its separate mounting boss."""

    outlet_w = OUTLET_X[1] - OUTLET_X[0]
    outlet_h = OUTLET_Y[1] - OUTLET_Y[0]
    outlet_center = (
        (OUTLET_X[0] + OUTLET_X[1]) / 2,
        (OUTLET_Y[0] + OUTLET_Y[1]) / 2,
    )

    with BuildPart() as body:
        with BuildSketch(Plane.XY):
            Circle(BODY_RADIUS)
            with Locations(outlet_center):
                Rectangle(outlet_w, outlet_h)
            # Rounded front-right corner around the mounting screw.
            with Locations(SCREW_B):
                Circle(BOSS_RADIUS)
        extrude(amount=BODY_HEIGHT)

        # Recessed inlet in the top face.
        with Locations((0.0, 0.0, BODY_HEIGHT)):
            Cylinder(
                INLET_RADIUS,
                INLET_DEPTH,
                align=(Align.CENTER, Align.CENTER, Align.MAX),
                mode=Mode.SUBTRACT,
            )

        # Mounting screw through the rounded corner.
        with Locations((*SCREW_B, 0.0)):
            Cylinder(
                SCREW_RADIUS,
                BODY_HEIGHT,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

    with BuildPart() as boss:
        with Locations((*SCREW_A, 0.0)):
            Cylinder(
                BOSS_RADIUS,
                BODY_HEIGHT,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
        with Locations((*SCREW_A, 0.0)):
            Cylinder(
                SCREW_RADIUS,
                BODY_HEIGHT,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

    return Compound(children=[body.part, boss.part])


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    blower = build_blower()
    export_part(blower, PART_NAME, here, color=COLOR)
    print(f"{PART_NAME}: volume={blower.volume:.4f} mm^3")
