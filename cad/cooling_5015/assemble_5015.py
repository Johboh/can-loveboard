"""Assemble the left / original Nextruder 5015 part-cooling set.

The mount and shroud are imported from their generated STEP files and the
purchased 5015 blower from ``cad/references``; no part geometry is rebuilt
here.  The transforms are the exact placements recovered from the legacy
``Sovol_Zero_Nextruder_Assembly_Example.step`` (sub-assembly
``06_5015_Cooling_And_Nozzle``) and verified with both-way boolean cuts
(zero residual volume).

Mating surfaces
---------------
* Part 1, ``Nextruder_5015_Mount`` (datum): its local ``Z = 0`` face is the
  underside that bolts to the top of the Nextruder ``40 mm`` heatsink fan; the
  local ``Z = 1.55`` face is the 5015 blower seat.
* Part 2, ``Nextruder_5015_Shroud``: the local ``Y = -15.63`` ear face is
  coplanar with the mount plate and its ``Ø3.4 mm`` ear hole aligns with the
  lower-left ``40 mm`` fan corner.  The r25.9 fan-saddle cut receives the
  round 5015 blower body, and the local ``Z = 66`` top opening slips over the
  blower outlet snout.
* Reference blower, ``Blower_5015``: its bottom face sits on the mount plate
  (world ``Z = 403.5``), the scroll axis is at ``(33.65, 240.15)`` and the
  flat outlet face at ``Y = 214.5`` mates with the shroud's front tower
  opening.

World coordinates are the Sovol Zero coordinates used by the legacy assembly.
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
from cad.render import PART_COLORS, RenderPart, render_svg

HERE = Path(__file__).resolve().parent
MOUNT_STEP = HERE / "Nextruder_5015_Mount.step"
SHROUD_STEP = HERE / "Nextruder_5015_Shroud.step"
BLOWER_STEP = HERE.parent / "references" / "Blower_5015.step"
NAME = "Nextruder_5015_Assembly"

# Sovol Zero world placement (left / original 5015 set).
MOUNT_MATRIX = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
MOUNT_OFFSET = (35.0, 235.0, 401.95)

# local X -> world X, local Y -> world -Z, local Z -> world Y
SHROUD_MATRIX = ((1, 0, 0), (0, 0, 1), (0, -1, 0))
SHROUD_OFFSET = (30.5, 152.5, 386.32)

# Blower frame: axis at local origin, bottom at Z = 0, outlet towards -Y.
BLOWER_MATRIX = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
BLOWER_OFFSET = (33.65, 240.15, 403.5)


def main() -> None:
    mount = import_step(MOUNT_STEP).moved(
        matrix_location(MOUNT_MATRIX, MOUNT_OFFSET)
    )
    shroud = import_step(SHROUD_STEP).moved(
        matrix_location(SHROUD_MATRIX, SHROUD_OFFSET)
    )
    blower = import_step(BLOWER_STEP).moved(
        matrix_location(BLOWER_MATRIX, BLOWER_OFFSET)
    )

    assembly = Compound(children=[mount, shroud, blower])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    render_svg(
        [
            RenderPart(mount, PART_COLORS["blue"], "5015 mount"),
            RenderPart(shroud, PART_COLORS["orange"], "5015 shroud"),
            RenderPart(blower, PART_COLORS["gray"], "5015 blower (reference)"),
        ],
        HERE / "renders" / f"{NAME}.svg",
        title="Nextruder 5015 part cooling",
    )

    print(f"{NAME}: volume={assembly.volume:.4f} mm^3")


if __name__ == "__main__":
    main()
