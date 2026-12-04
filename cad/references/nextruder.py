"""Helpers for the Nextruder reference assembly.

The Nextruder is composed from three separate sources, all placed in the Sovol
Zero world coordinates used by the legacy assembly:

* ``cad/references/nextruder.step`` - the Nextruder core (heatsink, extruder,
  fans, etc.) without the PCB or rear cover.
* ``hardware/v1/bom/can-loveboard_v1.step`` - the ``can-loveboard v1`` PCB
  assembly in its own KiCad frame.
* ``cad/C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`` - the modified
  Prusa rear printhead cover in its own frame.

The PCB and cover offsets below are the exact legacy world placements recovered
from the old Sovol Zero assembly (the board plate and cover are coincident with
the previous reference to ``0.0000 mm`` distance; only a translation is needed).
They are kept here so every integration assembly uses the same placement.

The full assembly is kept in the integration STEPs.  For the PNG renders the
PCB's tiny electronic components are dropped: they are invisible at assembly
scale, and they account for roughly half of the triangles.
"""

from __future__ import annotations

from pathlib import Path

from build123d import Compound, Pos, import_step

from cad.render import PART_COLORS, RenderPart

REPO_ROOT = Path(__file__).resolve().parents[2]
NEXTRUDER_STEP = Path(__file__).resolve().parent / "nextruder.step"
PCB_STEP = REPO_ROOT / "hardware" / "v1" / "bom" / "can-loveboard_v1.step"
REAR_COVER_STEP = (
    REPO_ROOT / "cad" / "C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step"
)

# World placement of the PCB (KiCad local frame -> Sovol Zero world).
PCB_OFFSET = (-99.4915, 361.45, 352.3199)
# World placement of the modified rear cover (local frame -> Sovol Zero world).
REAR_COVER_OFFSET = (38.5085, 211.7, 341.5699)

# Solids below this volume are small SMD parts, pins, and similar details.
PCB_RENDER_MIN_VOLUME: float = 10.0

REFERENCE_TOLERANCE: float = 2.0
REFERENCE_ANGULAR_TOLERANCE: float = 1.0


def load_nextruder() -> Compound:
    """Return the Nextruder core, PCB, and rear cover in world coordinates."""

    core = import_step(NEXTRUDER_STEP)
    pcb = import_step(PCB_STEP).moved(Pos(*PCB_OFFSET))
    rear_cover = import_step(REAR_COVER_STEP).moved(Pos(*REAR_COVER_OFFSET))
    return Compound(children=[core, pcb, rear_cover])


def nextruder_render_parts(
    nextruder: Compound | None = None,
) -> list[RenderPart]:
    """Return coloured, render-ready parts for the Nextruder assembly."""

    if nextruder is None:
        nextruder = load_nextruder()

    core, pcb, rear_cover = nextruder.children
    visible_pcb = Compound(
        children=[
            solid
            for solid in pcb.solids()
            if solid.volume > PCB_RENDER_MIN_VOLUME
        ]
    )

    mesh = {
        "tolerance": REFERENCE_TOLERANCE,
        "angular_tolerance": REFERENCE_ANGULAR_TOLERANCE,
    }
    return [
        RenderPart(core, PART_COLORS["steel"], "Nextruder core", **mesh),
        RenderPart(visible_pcb, PART_COLORS["teal"], "LoveBoard PCB", **mesh),
        RenderPart(rear_cover, PART_COLORS["red"], "Rear cover", **mesh),
    ]
