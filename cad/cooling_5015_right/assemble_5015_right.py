"""Assemble the right / mirrored Nextruder 5015 part-cooling set.

The mount and shroud are imported from their generated STEP files and the
purchased 5015 blower from ``cad/references/Blower_5015.step``; no part
geometry is rebuilt here.

Mating surfaces
---------------
* Part 1, ``Nextruder_5015_Right_Mount`` (datum): sits on the right side of the
  Nextruder (``world X = 65.0..70.0``) with two keyhole towers bolting to the
  right-hand ``40 mm`` heatsink-fan ``M3`` holes at ``(58.5, 178.5 / 210.5)``.
* Part 2, ``Nextruder_5015_Right_Shroud``: bottom face at ``world Y = 152.5``
  (``+3.5 mm`` above the ``8 mm`` nozzle tip), rising chute on the right side
  bolting to the mount arm at ``(67.5, 200.0)`` and receiving the ``5015``
  blower outlet snout at ``world X = [70.0, 85.0], Y = 210.0, Z = [372, 392]``.
* Reference blower, ``Blower_5015.step``: local thickness along ``Y``
  (``0..15 mm``) maps to ``world X = [85.0..70.0]`` with the circular intake
  aligned to the mount's open window at ``world X = 70.0`` and the local ``+Z``
  outlet snout feeding downward (``-Y_world``) into the shroud collar.

World coordinates are the Sovol Zero coordinates used by the integration
assemblies.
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
MOUNT_STEP = HERE / "Nextruder_5015_Right_Mount.step"
SHROUD_STEP = HERE / "Nextruder_5015_Right_Shroud.step"
BLOWER_STEP = HERE.parent / "references" / "Blower_5015.step"
NAME = "Nextruder_5015_Right_Assembly"

# Sovol Zero world placement (right / mirrored 5015 set).
# Mount local (x, y, z) -> world (70 - z, 174.5 + x, 424.7 - y)
MOUNT_MATRIX = ((0, 0, -1), (1, 0, 0), (0, -1, 0))
MOUNT_OFFSET = (70.0, 174.5, 424.7)

# Shroud local (x, y, z) -> world (14 + x, 152.5 + z, 411 - y)
SHROUD_MATRIX = ((1, 0, 0), (0, 0, 1), (0, -1, 0))
SHROUD_OFFSET = (14.0, 152.5, 411.0)

# True Blower_5015.step frame: local (x, y, z) -> world (85 - y, 235.4 - z, 399.5 + x)
# Places thickness in X=[70..85], intake at X=70 through mount window,
# and outlet snout in X=[70..85], Y=210.0, Z=[372.0..392.0] inside shroud collar.
BLOWER_MATRIX = ((0, -1, 0), (0, 0, -1), (1, 0, 0))
BLOWER_OFFSET = (85.0, 235.4, 399.5)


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

    total_volume = (
        mount.volume + shroud.volume + sum(s.volume for s in blower.solids())
    )
    assembly = Compound(children=[mount, shroud, blower])
    export_step(assembly, str(HERE / f"{NAME}.step"))

    render_png(
        [
            RenderPart(mount, PART_COLORS["teal"], "5015 right mount"),
            RenderPart(shroud, PART_COLORS["purple"], "5015 right shroud"),
            RenderPart(
                blower,
                PART_COLORS["gray"],
                "5015 blower (reference)",
                tolerance=0.8,
                angular_tolerance=0.6,
            ),
        ],
        HERE / "renders" / f"{NAME}.png",
        title="Nextruder 5015 right-side part cooling",
    )

    print(f"{NAME}: volume={total_volume:.4f} mm^3")


if __name__ == "__main__":
    main()
