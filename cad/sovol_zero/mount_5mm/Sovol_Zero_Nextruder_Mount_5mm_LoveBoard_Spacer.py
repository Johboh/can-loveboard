"""Sovol Zero -> Nextruder mount, 5 mm variant, 3.0 mm rear LoveBoard spacer.

Bridges the 3.00 mm gap between the rear face of Part 1 (world Z = 362.82)
and the front face of CXL Loveboard mount A4's lower mounting foot
(world Z = 359.82) when using 10.0 mm double-female (F-F) standoffs bolted
from the rear of Part 1.

Print flat on XY (Z = [0, 3.00] mm) in ASA, ABS, or PCCF with 100% infill /
4 perimeters so the M3 screws clamp rigidly without creeping.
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
    BuildPart,
    BuildSketch,
    Circle,
    Locations,
    Mode,
    Plane,
    SlotCenterToCenter,
    extrude,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# ---------------------------------------------------------------------------
SPACER_THICKNESS: float = 3.00
HOLE_PITCH: float = 12.00
SPACER_WIDTH: float = 6.60
M3_CLEARANCE_DIAMETER: float = 3.40

PART_NAME = "Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer"


def build_spacer():
    with BuildPart() as part:
        with BuildSketch(Plane.XY):
            SlotCenterToCenter(HOLE_PITCH, SPACER_WIDTH)
            with Locations((-HOLE_PITCH / 2, 0.0), (HOLE_PITCH / 2, 0.0)):
                Circle(M3_CLEARANCE_DIAMETER / 2, mode=Mode.SUBTRACT)
        extrude(amount=SPACER_THICKNESS)
    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    spacer = build_spacer()
    export_part(
        spacer,
        PART_NAME,
        here,
        color=PART_COLORS["green"],
        label="5 mm Mount - 3.0 mm LoveBoard Spacer",
    )
    print(f"{PART_NAME}: volume={spacer.volume:.4f} mm^3")
