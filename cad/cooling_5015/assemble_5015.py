"""Assemble the unified Nextruder 5015 part-cooling set (Option A, 1-piece shroud).

Imports the two generated printable STEP files (``Nextruder_5015_Mount`` and
``Nextruder_5015_Shroud``) and the purchased 5015 blower reference
(``cad/references/Blower_5015.step``); no part geometry is rebuilt here.

World coordinates are the Sovol Zero 5.0 mm mount + 10 mm F-F standoff
coordinates (nozzle tip at (30.50, 146.00, 382.82), rotated +X heaterblock).
"""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import Compound, export_step, import_step

from cad.common import matrix_location
from cad.render import PART_COLORS, RenderPart, render_png

HERE = Path(__file__).resolve().parent
MOUNT_STEP = HERE / "Nextruder_5015_Mount.step"
SHROUD_STEP = HERE / "Nextruder_5015_Shroud.step"
BLOWER_STEP = HERE.parent / "references" / "Blower_5015.step"
NAME = "Nextruder_5015_Assembly"

# Sovol Zero 5.0 mm + 10 mm F-F standoff world placement (0 mm lost X & 0 mm lost Y)
MOUNT_MATRIX = ((-1, 0, 0), (0, 1, 0), (0, 0, -1))
MOUNT_OFFSET = (42.50, 191.50, 406.82)

SHROUD_MATRIX = ((1, 0, 0), (0, 0, 1), (0, -1, 0))
SHROUD_OFFSET = (30.50, 148.50, 382.82)

BLOWER_MATRIX = ((1, 0, 0), (0, 0, -1), (0, 1, 0))
BLOWER_OFFSET = (48.00, 198.00, 406.82)


def main() -> None:
    mount = import_step(MOUNT_STEP).moved(matrix_location(MOUNT_MATRIX, MOUNT_OFFSET))
    shroud = import_step(SHROUD_STEP).moved(matrix_location(SHROUD_MATRIX, SHROUD_OFFSET))
    blower = import_step(BLOWER_STEP).moved(matrix_location(BLOWER_MATRIX, BLOWER_OFFSET))

    total_volume = (
        mount.volume
        + shroud.volume
        + sum(s.volume for s in blower.solids())
    )
    assembly = Compound(children=[mount, shroud, blower])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    render_png(
        [
            RenderPart(mount, PART_COLORS["blue"], "5015 mount frame"),
            RenderPart(shroud, PART_COLORS["orange"], "1-piece wrap-around shroud"),
            RenderPart(
                blower,
                PART_COLORS["gray"],
                "5015 blower (reference)",
                tolerance=0.8,
                angular_tolerance=0.6,
            ),
        ],
        HERE / "renders" / f"{NAME}.png",
        title="Nextruder 5015 part cooling (1-piece shroud)",
    )

    print(f"{NAME}: volume={total_volume:.4f} mm^3")


if __name__ == "__main__":
    main()
