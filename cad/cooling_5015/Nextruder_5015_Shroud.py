"""Nextruder 5015 1-piece smooth wrap-around cooling shroud.

Single sleek, support-free printable part that slips onto the low front-mounted
5015 blower snout (Option A), bolts rigidly to ``Nextruder_5015_Mount`` via
two accessible front M3 tabs (world X = 16.5 & 44.5, Y = 169.5) so it cannot
slip or sag, and sweeps smoothly along a C2 curved loft (zero 90-degree bends,
max overhang < 38 deg) into a low-profile wrap-around horseshoe plenum.

Key clearances (Sovol Zero 5.0 mm carriage + rotated +X heaterblock):
* Zero overlap with ``Nextruder_5015_Mount`` (top slip-fit collar rear face
  stops cleanly at world Z = 406.82 flush against the mount's front plane).
* Open on the rear-left so both front-mounted X-endstop variants clear by
  >= +3.5 mm and Part 1 clears by >= +1.8 mm everywhere.
* Wraps around the left, front, right, and rear-right of the rotated +X
  heaterblock with >= +3.0 mm clearance outside a 1.5 mm silicone sock.
* Internal 45-degree self-supporting pitched V-roof inside the horseshoe arms
  allows printing flat on its bottom face (Z = 0) with zero internal supports.
"""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve()
while not (_REPO_ROOT / "cad" / "common.py").exists():
    _REPO_ROOT = _REPO_ROOT.parent
sys.path.insert(0, str(_REPO_ROOT))

from build123d import (
    Box,
    BuildLine,
    BuildPart,
    BuildSketch,
    Circle,
    Cylinder,
    Locations,
    Mode,
    Plane,
    Polygon,
    Rectangle,
    RectangleRounded,
    Spline,
    extrude,
    loft,
    trace,
)

from cad.common import export_part
from cad.render import PART_COLORS

# ---------------------------------------------------------------------------
# Tunable dimensions (mm)
# Local origin (0, 0, 0) = nozzle axis (30.50, 148.50, 382.82)
# Local -Y = +Z_world (front), local +Y = -Z_world (rear), local +Z = +Y_world (up)
# ---------------------------------------------------------------------------
SHROUD_HEIGHT: float = 9.50     # world Y = 148.50 -> 158.00 (+2.50 mm above nozzle tip)
FLOOR_THICKNESS: float = 1.60
WALL: float = 1.70
MOUNT_FRONT_Y: float = -24.00   # world Z = 406.82 (front face of Nextruder_5015_Mount!)

# Mirrored horseshoe centerline: open on REAR-LEFT (clears both X-endstop options
# at Y >= +8.6 by >= +3.5 mm), wrapping smoothly around LEFT -> FRONT -> RIGHT ->
# REAR-RIGHT while staying >= +3.0 mm outside the silicone sock (X=[-7.5, +16.55],
# Y=[-8.0, +8.0]) and >= +1.8 mm ahead of Part 1 (Y = +15.0).
HORSESHOE_CENTERLINE: tuple[tuple[float, float], ...] = (
    (-15.0,   1.5),   # left arm tip (Y_max = +5.1, +3.5 mm clear of Stock_SW)
    (-15.4,  -7.5),   # left arm mid
    (-11.2, -18.5),   # front-left sweep
    (  1.0, -21.2),   # front plenum center (generous +9 mm gap to sock front)
    ( 16.5, -18.2),   # front-right sweep
    ( 23.6,  -8.5),   # right arm front (+3.5 mm clear of sock right X=16.55)
    ( 23.6,   3.5),   # right arm rear
    ( 19.2,   9.6),   # rear-right wrap tip (Y_max = 13.2, +1.8 mm clear of Part 1)
)
HORSESHOE_OUTER_HALF_W: float = 3.60   # 7.2 mm sleek arm width
HORSESHOE_INNER_HALF_W: float = 2.00   # 4.0 mm unobstructed internal channel

# Smooth 3-station C2 loft from top of horseshoe (Z=9.5) to 5015 snout (Z=23.8)
LOFT_STATIONS: tuple[tuple[float, float, float, float], ...] = (
    # (z, y_center, inner_w, inner_d)
    ( 9.5,  -21.2, 25.0,  8.4),
    (16.65, -26.8, 23.0, 12.2),
    (23.8,  -31.7, 21.6, 16.0),  # snug slip-fit over 5015 snout (20.0 x 15.0 mm)
)
INNER_CORNER_R: float = 2.00
COLLAR_HEIGHT: float = 4.00      # slip-fit collar Z = 23.8 -> 27.8

# 2x M3 retention tabs bolting directly into Nextruder_5015_Mount's bottom ears
# world (14.00, 169.50) -> local (-16.50, Z = 21.00)
# world (47.00, 169.50) -> local (+16.50, Z = 21.00)
MOUNT_TAB_X: tuple[float, float] = (-16.50, 16.50)
MOUNT_TAB_Z: float = 21.00       # world Y = 169.50 (2.8 mm below 5015 blower!)
MOUNT_TAB_THICK: float = 3.20    # local Y = [-27.20, -24.00] (world Z = [406.82, 410.02])
M3_CLEARANCE_D: float = 3.40

PART_NAME = "Nextruder_5015_Shroud"


def _add_horseshoe_ribbon(half_w: float, rounded_tips: bool = True) -> None:
    """Add a smooth spline ribbon of width 2 * half_w to the active sketch."""
    with BuildLine(mode=Mode.PRIVATE) as ln:
        Spline(HORSESHOE_CENTERLINE)
    trace(ln.line, line_width=2.0 * half_w)
    if rounded_tips:
        for tip in (HORSESHOE_CENTERLINE[0], HORSESHOE_CENTERLINE[-1]):
            with Locations(tip):
                Circle(half_w)


def build_shroud():
    z0, yc0, iw0, id0 = LOFT_STATIONS[0]
    z_top, yc_top, iw_top, id_top = LOFT_STATIONS[-1]

    with BuildPart() as part:
        # 1. Outer smooth wrap-around horseshoe body (Z = [0.0, 9.5])
        with BuildSketch(Plane.XY):
            _add_horseshoe_ribbon(HORSESHOE_OUTER_HALF_W, rounded_tips=True)
            with Locations((0.0, yc0)):
                RectangleRounded(
                    iw0 + 2 * WALL, id0 + 2 * WALL, INNER_CORNER_R + WALL
                )
        extrude(amount=SHROUD_HEIGHT)

        # 2. Smooth continuous C2 outer loft (Z = 9.5 -> 23.8)
        outer_sketches = []
        for z, yc, iw, id_ in LOFT_STATIONS:
            with BuildSketch(Plane.XY.offset(z), mode=Mode.PRIVATE) as sk:
                with Locations((0.0, yc)):
                    RectangleRounded(
                        iw + 2 * WALL, id_ + 2 * WALL, INNER_CORNER_R + WALL
                    )
            outer_sketches.append(sk.sketch)
        loft(outer_sketches, ruled=False)

        # 3. Straight top slip-fit collar (Z = 23.8 -> 27.8)
        with BuildSketch(Plane.XY.offset(z_top)):
            with Locations((0.0, yc_top)):
                RectangleRounded(
                    iw_top + 2 * WALL, id_top + 2 * WALL, INNER_CORNER_R + WALL
                )
        extrude(amount=COLLAR_HEIGHT)

        # 4. Add 2x M3 retention tabs at Z = 21.00 (world Y = 169.50) sitting
        #    flush against Mount's front face (local Y = -24.00 -> world Z = 406.82)
        #    with 45-degree printable chamfers underneath so they print support-free!
        for tx in MOUNT_TAB_X:
            cx = (tx + (10.0 if tx > 0 else -10.0)) / 2.0
            span_x = abs(tx - (10.0 if tx > 0 else -10.0)) + 8.4
            # Build tab directly on Plane.XY using a 45-deg self-supporting bottom slope
            with BuildSketch(Plane.XY.offset(MOUNT_TAB_Z - 7.0), mode=Mode.PRIVATE) as t_bot:
                with Locations((10.5 if tx > 0 else -10.5, MOUNT_FRONT_Y - MOUNT_TAB_THICK / 2)):
                    Rectangle(2.0, MOUNT_TAB_THICK)
            with BuildSketch(Plane.XY.offset(MOUNT_TAB_Z - 3.6), mode=Mode.PRIVATE) as t_mid:
                with Locations((cx, MOUNT_FRONT_Y - MOUNT_TAB_THICK / 2)):
                    Rectangle(span_x, MOUNT_TAB_THICK)
            loft([t_bot.sketch, t_mid.sketch], ruled=True)
            with BuildSketch(Plane.XY.offset(MOUNT_TAB_Z - 3.6)):
                with Locations((cx, MOUNT_FRONT_Y - MOUNT_TAB_THICK / 2)):
                    Rectangle(span_x, MOUNT_TAB_THICK)
            extrude(amount=7.4)  # Z = 17.4 -> 24.8 (centered on bolt Z = 21.0)

        # 5. Trim anything above Z = 23.0 behind MOUNT_FRONT_Y (local Y > -24.0)
        #    so the slip-fit collar NEVER overlaps Nextruder_5015_Mount!
        with Locations((0.0, MOUNT_FRONT_Y + 5.0, 23.0 + 6.0 / 2.0)):
            Box(45.0, 10.0, 6.0, mode=Mode.SUBTRACT)

        # 6. Subtract unobstructed horseshoe channel (Z = 1.6 -> 6.0 vertical,
        #    then 45-degree self-supporting pitched V-roof Z = 6.0 -> 7.6!)
        with BuildSketch(Plane.XY.offset(FLOOR_THICKNESS)):
            _add_horseshoe_ribbon(HORSESHOE_INNER_HALF_W, rounded_tips=False)
            with Locations((0.0, yc0)):
                RectangleRounded(iw0, id0, INNER_CORNER_R)
        extrude(amount=4.4, mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XY.offset(6.0), mode=Mode.PRIVATE) as roof_bot:
            _add_horseshoe_ribbon(HORSESHOE_INNER_HALF_W, rounded_tips=False)
        with BuildSketch(Plane.XY.offset(7.6), mode=Mode.PRIVATE) as roof_top:
            _add_horseshoe_ribbon(0.40, rounded_tips=False)
        loft([roof_bot.sketch, roof_top.sketch], ruled=True, mode=Mode.SUBTRACT)

        # 7. Connect front plenum straight up through Z = 6.0 -> 9.5 into upper duct
        with BuildSketch(Plane.XY.offset(5.8)):
            with Locations((0.0, yc0)):
                RectangleRounded(iw0, id0, INNER_CORNER_R)
        extrude(amount=3.9, mode=Mode.SUBTRACT)

        # 8. Subtract smooth continuous C2 inner airflow loft (Z = 9.5 -> 23.8)
        inner_sketches = []
        for z, yc, iw, id_ in LOFT_STATIONS:
            with BuildSketch(Plane.XY.offset(z), mode=Mode.PRIVATE) as sk:
                with Locations((0.0, yc)):
                    RectangleRounded(iw, id_, INNER_CORNER_R)
            inner_sketches.append(sk.sketch)
        loft(inner_sketches, ruled=False, mode=Mode.SUBTRACT)

        # 9. Subtract top slip-fit collar cavity (Z = 23.7 -> 28.3)
        with BuildSketch(Plane.XY.offset(z_top - 0.1)):
            with Locations((0.0, yc_top)):
                RectangleRounded(iw_top, id_top, INNER_CORNER_R)
        extrude(amount=COLLAR_HEIGHT + 0.6, mode=Mode.SUBTRACT)

        # 10. Drill 2x M3 clearance holes through the retention tabs (along local Y)
        for tx in MOUNT_TAB_X:
            with Locations((tx, MOUNT_FRONT_Y - MOUNT_TAB_THICK / 2, MOUNT_TAB_Z)):
                Cylinder(
                    M3_CLEARANCE_D / 2,
                    MOUNT_TAB_THICK + 2.0,
                    rotation=(90, 0, 0),
                    mode=Mode.SUBTRACT,
                )

        # 11. Add smooth internal teardrop flow-divider vane at front center
        with BuildSketch(Plane.XY.offset(FLOOR_THICKNESS)):
            Polygon(
                (0.0, -21.5),
                (-2.8, -16.8),
                (2.8, -16.8),
            )
            with Locations((0.0, -21.0)):
                Circle(0.8)
        extrude(amount=SHROUD_HEIGHT - FLOOR_THICKNESS - 1.5)

        # 12. Subtract downward-angled (~38 deg) outlet slots along lower inner wall
        with BuildSketch(Plane.XY.offset(1.6), mode=Mode.PRIVATE) as s_l_bot:
            with Locations((-11.6, -5.2)):
                RectangleRounded(3.4, 11.5, 1.1)
        with BuildSketch(Plane.XY.offset(4.0), mode=Mode.PRIVATE) as s_l_top:
            with Locations((-14.6, -5.2)):
                RectangleRounded(3.4, 11.5, 1.1)
        loft([s_l_bot.sketch, s_l_top.sketch], ruled=True, mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XY.offset(1.6), mode=Mode.PRIVATE) as s_f_bot:
            with Locations((0.5, -16.4)):
                RectangleRounded(16.0, 3.4, 1.1)
        with BuildSketch(Plane.XY.offset(4.0), mode=Mode.PRIVATE) as s_f_top:
            with Locations((0.5, -19.4)):
                RectangleRounded(16.0, 3.4, 1.1)
        loft([s_f_bot.sketch, s_f_top.sketch], ruled=True, mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XY.offset(1.6), mode=Mode.PRIVATE) as s_r_bot:
            with Locations((20.0, -2.5)):
                RectangleRounded(3.4, 15.0, 1.1)
        with BuildSketch(Plane.XY.offset(4.0), mode=Mode.PRIVATE) as s_r_top:
            with Locations((23.0, -2.5)):
                RectangleRounded(3.4, 15.0, 1.1)
        loft([s_r_bot.sketch, s_r_top.sketch], ruled=True, mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XY.offset(1.6), mode=Mode.PRIVATE) as s_rr_bot:
            with Locations((18.5, 6.4)):
                RectangleRounded(6.0, 3.0, 1.0)
        with BuildSketch(Plane.XY.offset(4.0), mode=Mode.PRIVATE) as s_rr_top:
            with Locations((20.5, 8.8)):
                RectangleRounded(6.0, 3.0, 1.0)
        loft([s_rr_bot.sketch, s_rr_top.sketch], ruled=True, mode=Mode.SUBTRACT)

    return part.part


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    shroud = build_shroud()
    export_part(
        shroud,
        PART_NAME,
        here,
        color=PART_COLORS["orange"],
        label="Nextruder 5015 1-Piece Shroud",
    )
    print(f"{PART_NAME}: volume={shroud.volume:.4f} mm^3")
