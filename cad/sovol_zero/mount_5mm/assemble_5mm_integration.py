"""Integration assembly: 5 mm Sovol Zero carriage mounted on the Nextruder.

The Nextruder is composed from ``cad/references/nextruder.step`` (core),
``hardware/v1/bom/can-loveboard_v1.step`` (PCB), and
``cad/C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`` (rear cover), all
placed in world coordinates by ``cad.references.nextruder``.  Part 1 and Part 2
use the exact world placements from ``assemble_5mm.py``; no part geometry is
rebuilt here.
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
from cad.references.nextruder import load_nextruder, nextruder_render_parts
from cad.render import PART_COLORS, RenderPart, render_png
from cad.sovol_zero.mount_5mm.assemble_5mm import (
    P1_MATRIX,
    P1_OFFSET,
    P2_MATRIX,
    P2_OFFSET,
)

HERE = Path(__file__).resolve().parent
P1_STEP = HERE / "Sovol_Zero_Nextruder_Mount_5mm_P1_FrontPlate.step"
P2_STEP = HERE / "Sovol_Zero_Nextruder_Mount_5mm_P2_TopBridge.step"
NAME = "Sovol_Zero_Nextruder_Mount_5mm_Integration"

INTEGRATION_VIEWS = (
    ("Isometric", (1.0, -1.0, 1.0)),
    ("Front-left", (-1.0, -1.0, 1.0)),
    ("Rear-right", (1.0, 1.0, 1.0)),
)


def main() -> None:
    nextruder = load_nextruder()
    p1 = import_step(P1_STEP).moved(matrix_location(P1_MATRIX, P1_OFFSET))
    p2 = import_step(P2_STEP).moved(matrix_location(P2_MATRIX, P2_OFFSET))

    assembly = Compound(children=[nextruder, p1, p2])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    # Sum the components before rendering: the renderer's triangulation pass
    # can invalidate the parent compound's cached volume in build123d.
    total_volume = sum(s.volume for s in nextruder.solids()) + p1.volume + p2.volume

    render_png(
        [
            *nextruder_render_parts(nextruder),
            RenderPart(p1, PART_COLORS["blue"], "Part 1 - front plate"),
            RenderPart(p2, PART_COLORS["orange"], "Part 2 - top bridge"),
        ],
        HERE / "renders" / f"{NAME}.png",
        title="Nextruder on the Sovol Zero 5 mm carriage",
        views=INTEGRATION_VIEWS,
    )

    print(f"{NAME}: volume={total_volume:.4f} mm^3")


if __name__ == "__main__":
    main()
