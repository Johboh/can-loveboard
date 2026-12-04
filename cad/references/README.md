# Reference Parts

Purchased parts modelled here are **not printable/CNC outputs**. They exist so
the generated assemblies can show the real hardware in place and so clearances
can be checked.

| Part | Source | Notes |
|---|---|---|
| Prusa `5015` 5V blower | [`Blower_5015.py`](Blower_5015.py) / [`.step`](Blower_5015.step) / [`.stl`](Blower_5015.stl) | `50 x 50 x 15 mm` 5V 3-pin blower (CORE One / XL+). Modelled in its own frame (axis on local `Z`, bottom at `Z = 0`, outlet towards `-Y`) and placed in [`../cooling_5015/Nextruder_5015_Assembly.step`](../cooling_5015/Nextruder_5015_Assembly.step) at `(33.65, 240.15, 403.5)` mm in Sovol Zero world coordinates. |

The source reproduces the legacy `Prusa_5015_5V_Blower.step` geometry exactly:
equal volume and bounding box with zero residual volume in both boolean
directions. The part has a scroll body, front outlet duct, top inlet recess,
two `M2.5` mounting holes on a `42.5 mm` square pattern, and a separate rear
mounting boss.

Run with `.venv\Scripts\python cad\references\Blower_5015.py`; the solid
3-view SVG preview is written to [`renders/Blower_5015.svg`](renders/Blower_5015.svg).
