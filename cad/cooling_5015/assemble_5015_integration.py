"""Integration assembly: 5015 cooling mounted on the Nextruder.

This is a presentation/clearance assembly, not a printable part.  The
Nextruder is composed from ``cad/references/nextruder.step`` (core),
``hardware/v1/bom/can-loveboard_v1.step`` (PCB), and
``cad/C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`` (rear cover), all
placed in Sovol Zero world coordinates by ``cad.references.nextruder``.  The
5015 mount, shroud, and reference blower reuse the exact world placements from
``assemble_5015.py``.

The purchased blower is included so the outlet-to-shroud fit can be checked in
context.  No geometry is rebuilt here; every component comes from its own
STEP file.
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
from cad.cooling_5015.assemble_5015 import (
    BLOWER_MATRIX,
    BLOWER_OFFSET,
    MOUNT_MATRIX,
    MOUNT_OFFSET,
    SHROUD_MATRIX,
    SHROUD_OFFSET,
)
from cad.references.nextruder import load_nextruder, nextruder_render_parts
from cad.render import PART_COLORS, RenderPart, render_png

HERE = Path(__file__).resolve().parent
MOUNT_STEP = HERE / "Nextruder_5015_Mount.step"
SHROUD_STEP = HERE / "Nextruder_5015_Shroud.step"
BLOWER_STEP = HERE.parent / "references" / "Blower_5015.step"
NAME = "Nextruder_5015_Integration"

# Front, opposite-front, and rear angles show both the cooling set and the
# PCB / rear cover that now live behind the Nextruder core.
INTEGRATION_VIEWS = (
    ("Isometric", (1.0, -1.0, 1.0)),
    ("Front-left", (-1.0, -1.0, 1.0)),
    ("Rear-right", (1.0, 1.0, 1.0)),
)


def main() -> None:
    nextruder = load_nextruder()

    mount = import_step(MOUNT_STEP).moved(
        matrix_location(MOUNT_MATRIX, MOUNT_OFFSET)
    )
    shroud = import_step(SHROUD_STEP).moved(
        matrix_location(SHROUD_MATRIX, SHROUD_OFFSET)
    )
    blower = import_step(BLOWER_STEP).moved(
        matrix_location(BLOWER_MATRIX, BLOWER_OFFSET)
    )

    assembly = Compound(children=[nextruder, mount, shroud, blower])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    # Sum the components before rendering: the renderer's triangulation pass
    # can invalidate the parent compound's cached volume in build123d.
    total_volume = (
        sum(s.volume for s in nextruder.solids())
        + mount.volume
        + shroud.volume
        + sum(s.volume for s in blower.solids())
    )

    render_png(
        [
            *nextruder_render_parts(nextruder),
            RenderPart(mount, PART_COLORS["blue"], "5015 mount"),
            RenderPart(shroud, PART_COLORS["orange"], "5015 shroud"),
            RenderPart(blower, PART_COLORS["gray"], "5015 blower (reference)", tolerance=0.8, angular_tolerance=0.6),
        ],
        HERE / "renders" / f"{NAME}.png",
        title="Nextruder with 5015 part cooling",
        views=INTEGRATION_VIEWS,
    )

    print(f"{NAME}: volume={total_volume:.4f} mm^3")


if __name__ == "__main__":
    main()
