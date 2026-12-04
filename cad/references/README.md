# Reference Parts

Reference parts used by the generated assemblies are **not printable/CNC
outputs**. They exist so the assemblies can show the real hardware in place and
so clearances can be checked.

| Part | Source | Notes |
|---|---|---|
| Prusa `5015` 5V blower | [`Blower_5015.py`](Blower_5015.py) / [`.step`](Blower_5015.step) / [`.stl`](Blower_5015.stl) | `50 x 50 x 15 mm` 5V 3-pin blower (CORE One / XL+). Modelled in its own frame (axis on local `Z`, bottom at `Z = 0`, outlet towards `-Y`) and placed in [`../cooling_5015/Nextruder_5015_Assembly.step`](../cooling_5015/Nextruder_5015_Assembly.step) at `(33.65, 240.15, 403.5)` mm in Sovol Zero world coordinates. |
| Nextruder core | [`nextruder.step`](nextruder.step) | Heatsink, extruder, fans, and the rest of the Nextruder core in Sovol Zero world coordinates, without the PCB, rear cover, X-carriage mount, or `5015` part cooling. |
| `can-loveboard v1` PCB | [`../../hardware/v1/bom/can-loveboard_v1.step`](../../hardware/v1/bom/can-loveboard_v1.step) | KiCad 3D board + component assembly in its own frame. Placed at `PCB_OFFSET` in [`nextruder.py`](nextruder.py) to match the legacy Sovol Zero assembly. |
| Modified rear cover | [`../C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`](../C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step) | Modified Prusa rear printhead cover in its own frame. Placed at `REAR_COVER_OFFSET` in [`nextruder.py`](nextruder.py) to match the legacy Sovol Zero assembly. |

The blower source reproduces the legacy `Prusa_5015_5V_Blower.step` geometry
exactly: equal volume and bounding box with zero residual volume in both
boolean directions. The part has a scroll body, front outlet duct, top inlet
recess, two `M2.5` mounting holes on a `42.5 mm` square pattern, and a separate
rear mounting boss.

Run with `.venv\Scripts\python cad\references\Blower_5015.py`; the solid
3-view SVG preview is written to [`renders/Blower_5015.svg`](renders/Blower_5015.svg).

[`nextruder.py`](nextruder.py) composes the Nextruder from `nextruder.step`, the
`can-loveboard v1` PCB, and the modified rear cover, placing the latter two with
the exact legacy world offsets. It also prepares the coloured render parts used
by the integration assemblies. The integration STEPs keep the full assembly; the
SVG render drops only the tiny PCB components that are invisible at assembly
scale.
