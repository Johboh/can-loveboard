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

from build123d import Compound, Pos, export_step, import_step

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
SPACER_STEP = HERE / "Sovol_Zero_Nextruder_Mount_5mm_LoveBoard_Spacer.step"
NAME = "Sovol_Zero_Nextruder_Mount_5mm_Integration"

# Offset from the 8 mm + 12 mm standoff reference pose to the 5 mm + 10 mm F-F
# standoff pose: -3.0 mm in Y_up (nozzle at Y=146.00) and -3.5 mm in Z_front
# (heatsink rear at Z=377.82, 10.0 mm ahead of Part 1 front face Z=367.82).
NEXTRUDER_5MM_OFFSET = (0.0, -3.0, -3.5)

# 3.0 mm printed spacer bridging CXL Loveboard mount (Z=359.82) to Part 1 rear
# face (Z=362.82) across the two M3 holes at (38.50, 208.70) & (50.50, 208.70).
SPACER_OFFSET = (44.50, 208.70, 359.82)

INTEGRATION_VIEWS = (
    ("Isometric", (1.0, -1.0, 1.0)),
    ("Front-left", (-1.0, -1.0, 1.0)),
    ("Rear-right", (1.0, 1.0, 1.0)),
)


def main() -> None:
    nextruder_ref = load_nextruder()
    shift = Pos(*NEXTRUDER_5MM_OFFSET)
    nextruder = Compound(children=[c.moved(shift) for c in nextruder_ref.children])
    p1 = import_step(P1_STEP).moved(matrix_location(P1_MATRIX, P1_OFFSET))
    p2 = import_step(P2_STEP).moved(matrix_location(P2_MATRIX, P2_OFFSET))
    spacer = import_step(SPACER_STEP).moved(Pos(*SPACER_OFFSET))

    assembly = Compound(children=[nextruder, p1, p2, spacer])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    # Sum the components before rendering: the renderer's triangulation pass
    # can invalidate the parent compound's cached volume in build123d.
    total_volume = (
        sum(s.volume for s in nextruder.solids())
        + p1.volume
        + p2.volume
        + spacer.volume
    )

    render_png(
        [
            *nextruder_render_parts(nextruder),
            RenderPart(p1, PART_COLORS["blue"], "Part 1 - front plate"),
            RenderPart(p2, PART_COLORS["orange"], "Part 2 - top bridge"),
            RenderPart(spacer, PART_COLORS["green"], "3.0 mm LoveBoard spacer"),
        ],
        HERE / "renders" / f"{NAME}.png",
        title="Nextruder on the Sovol Zero 5 mm carriage (10 mm F-F standoffs)",
        views=INTEGRATION_VIEWS,
    )

    print(f"{NAME}: volume={total_volume:.4f} mm^3")


if __name__ == "__main__":
    main()
