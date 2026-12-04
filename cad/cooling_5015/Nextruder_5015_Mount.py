"""Nextruder 5015 part-cooling mount (left / original variant).

A 1.55 mm laser-cut / CNC / printed plate that carries the 5015 blower and the
left-hand 5015 shroud.  Coordinates are the same as the legacy STEP file.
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
    Locations,
    Mode,
    Plane,
    Polyline,
    extrude,
    make_face,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
PLATE_THICKNESS: float = 1.55

# Outer profile in the XY plane, CCW.
OUTLINE: tuple[tuple[float, float], ...] = (
    (-27.0, 31.0),
    (-27.0, -15.5),
    (-3.5, -15.5),
    (-3.5, -21.0),
    (-11.5, -21.0),
    (-11.5, -28.5),
    (-3.5, -28.5),
    (27.5, -28.5),
    (27.5, -21.5),
    (25.0, -21.5),
    (25.0, -11.0),
    (-3.0, -11.0),
    (-3.0, 31.0),
    (-14.0, 31.0),
)

# (x, y, diameter)
HOLES: tuple[tuple[float, float, float], ...] = (
    (-22.5, 27.0, 2.70),
    (20.0, -15.5, 2.70),
    (-8.5, -24.5, 3.40),
    (23.5, -24.5, 3.40),
)

PART_NAME = "Nextruder_5015_Mount"


def build_mount():
    with BuildPart() as part:
        with BuildSketch(Plane.XY):
            with BuildLine():
                Polyline(*OUTLINE, close=True)
            make_face()
            for x, y, diameter in HOLES:
                with Locations((x, y)):
                    Circle(diameter / 2, mode=Mode.SUBTRACT)
        extrude(amount=PLATE_THICKNESS)
    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    mount = build_mount()
    export_part(mount, PART_NAME, here, color=PART_COLORS["blue"])
    print(f"{PART_NAME}: volume={mount.volume:.4f} mm^3")
