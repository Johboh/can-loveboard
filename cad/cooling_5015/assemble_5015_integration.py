"""Integration assembly: 1-piece 5015 wrap-around cooling mounted on the Nextruder.

Composes the Nextruder core + ``can-loveboard v1`` PCB + modified rear cover
(shifted to the Sovol Zero 5.0 mm + 10 mm F-F standoff pose), adds the rotated
(+X) ``nextruder_nozzle.step`` reference, and places the 2-part 5015 cooling
assembly using the exact transforms from ``assemble_5015.py``.
"""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import Compound, Pos, export_step, import_step

from cad.common import matrix_location
from cad.cooling_5015.assemble_5015 import (
    BLOWER_MATRIX,
    BLOWER_OFFSET,
    BLOWER_STEP,
    MOUNT_MATRIX,
    MOUNT_OFFSET,
    MOUNT_STEP,
    SHROUD_MATRIX,
    SHROUD_OFFSET,
    SHROUD_STEP,
)
from cad.references.nextruder import load_nextruder, nextruder_render_parts
from cad.render import PART_COLORS, RenderPart, render_png

HERE = Path(__file__).resolve().parent
NOZZLE_STEP = HERE.parent / "references" / "nextruder_nozzle.step"
NAME = "Nextruder_5015_Integration"

NEXTRUDER_5MM_OFFSET = (0.0, -3.0, -3.5)
NOZZLE_MATRIX = ((-1, 0, 0), (0, 0, 1), (0, 1, 0))
NOZZLE_OFFSET = (30.50, 151.50, 382.82)

INTEGRATION_VIEWS = (
    ("Isometric", (1.0, -1.0, 1.0)),
    ("Front-left", (-1.0, -1.0, 1.0)),
    ("Rear-right", (1.0, 1.0, 1.0)),
)


def main() -> None:
    nextruder_ref = load_nextruder()
    shift = Pos(*NEXTRUDER_5MM_OFFSET)
    nextruder = Compound(children=[c.moved(shift) for c in nextruder_ref.children])
    nozzle = import_step(NOZZLE_STEP).moved(matrix_location(NOZZLE_MATRIX, NOZZLE_OFFSET))

    mount = import_step(MOUNT_STEP).moved(matrix_location(MOUNT_MATRIX, MOUNT_OFFSET))
    shroud = import_step(SHROUD_STEP).moved(matrix_location(SHROUD_MATRIX, SHROUD_OFFSET))
    blower = import_step(BLOWER_STEP).moved(matrix_location(BLOWER_MATRIX, BLOWER_OFFSET))

    assembly = Compound(children=[nextruder, nozzle, mount, shroud, blower])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    total_volume = (
        sum(s.volume for s in nextruder.solids())
        + sum(s.volume for s in nozzle.solids())
        + mount.volume
        + shroud.volume
        + sum(s.volume for s in blower.solids())
    )

    render_png(
        [
            *nextruder_render_parts(nextruder),
            RenderPart(nozzle, (0.82, 0.68, 0.24), "Nextruder nozzle (+X)"),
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
        title="Nextruder with 1-piece 5015 wrap-around cooling",
        views=INTEGRATION_VIEWS,
    )

    print(f"{NAME}: volume={total_volume:.4f} mm^3")


if __name__ == "__main__":
    main()
