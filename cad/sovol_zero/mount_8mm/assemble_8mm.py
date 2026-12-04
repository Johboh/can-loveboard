"""Assemble the Sovol Zero 8 mm Nextruder carriage from the generated STEPs.

The two machined plates are imported from their own STEP files; no part
geometry is rebuilt here.  The transforms below are the exact placements
recovered from the legacy ``Sovol_Zero_Nextruder_Mount_8mm_Assembly.step`` and
verified with a both-way boolean cut (zero residual volume).

Mating surfaces
---------------
* Part 1 (front plate) is the datum and stays at the origin.
* Part 2 (top bridge) is rotated so that its local ``Y = 0`` edge face lies on
  Part 1's local ``Z = 0`` face, and its local ``Z = 0`` face is flush with
  Part 1's local ``Y = 0`` face.  In the assembled world frame Part 2 hangs
  below Part 1's rear edge; the two 8 mm plates are perpendicular.

Coordinates are the Sovol Zero world coordinates used by the legacy assembly.
"""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import Compound, export_step, export_stl, import_step

from cad.common import matrix_location
from cad.render import PART_COLORS, RenderPart, render_svg

HERE = Path(__file__).resolve().parent
P1_STEP = HERE / "Sovol_Zero_Nextruder_Mount_8mm_P1_FrontPlate.step"
P2_STEP = HERE / "Sovol_Zero_Nextruder_Mount_8mm_P2_TopBridge.step"
NAME = "Sovol_Zero_Nextruder_Mount_8mm"

# Sovol Zero world placement (8 mm variant).
P1_MATRIX = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
P1_OFFSET = (67.45, 153.50, 361.32)
P2_MATRIX = ((1, 0, 0), (0, 0, 1), (0, -1, 0))
P2_OFFSET = (23.52, 198.25, 361.32)

# Flat single-plate machining layout (4.00 mm gap between the two plates).
P2_NESTED_OFFSET = (8.785, 52.45, 0.0)

# Fused 1-piece fit-test placement: Part 1 at the origin, Part 2 at the same
# relative pose as in the assembly (this is the legacy FitTest orientation).
P2_FIT_MATRIX = ((0, 0, 1), (-1, 0, 0), (0, -1, 0))
P2_FIT_OFFSET = (44.75, 43.93, 0.0)


def main() -> None:
    p1 = import_step(P1_STEP)
    p2 = import_step(P2_STEP)

    p1_placed = p1.moved(matrix_location(P1_MATRIX, P1_OFFSET))
    p2_placed = p2.moved(matrix_location(P2_MATRIX, P2_OFFSET))
    assembly = Compound(children=[p1_placed, p2_placed])
    export_step(assembly, str(HERE / f"{NAME}_Assembly.step"))

    p2_nested = p2.moved(
        matrix_location(((1, 0, 0), (0, 1, 0), (0, 0, 1)), P2_NESTED_OFFSET)
    )
    nested = Compound(children=[p1, p2_nested])
    export_step(nested, str(HERE / f"{NAME}_SinglePlate_Nested.step"))

    fit_test = p1.fuse(p2.moved(matrix_location(P2_FIT_MATRIX, P2_FIT_OFFSET)))
    export_stl(fit_test, str(HERE / f"{NAME}_FitTest_1Piece.stl"), tolerance=0.005)

    renders = HERE / "renders"
    renders.mkdir(exist_ok=True)
    render_svg(
        [
            RenderPart(p1_placed, PART_COLORS["blue"], "Part 1 - front plate"),
            RenderPart(p2_placed, PART_COLORS["orange"], "Part 2 - top bridge"),
        ],
        renders / f"{NAME}_Assembly.svg",
        title=f"{NAME} assembly",
    )
    render_svg(
        [
            RenderPart(p1, PART_COLORS["blue"], "Part 1 - front plate"),
            RenderPart(p2_nested, PART_COLORS["orange"], "Part 2 - top bridge"),
        ],
        renders / f"{NAME}_SinglePlate_Nested.svg",
        title=f"{NAME} single-plate nested layout",
    )
    render_svg(
        [RenderPart(fit_test, PART_COLORS["green"], "Fused fit-test piece")],
        renders / f"{NAME}_FitTest_1Piece.svg",
        title=f"{NAME} fused fit-test piece",
    )

    print(
        f"{NAME}: assembly volume={assembly.volume:.4f} mm^3, "
        f"nested volume={nested.volume:.4f} mm^3, "
        f"fit-test volume={fit_test.volume:.4f} mm^3"
    )


if __name__ == "__main__":
    main()
