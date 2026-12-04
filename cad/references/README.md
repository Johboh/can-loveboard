# Reference Parts

Reference parts used by the generated assemblies are **not printable/CNC
outputs**. They exist so the assemblies can show the real hardware in place and
so clearances can be checked.

| Part | Source | Notes |
|---|---|---|
| Prusa `5015` 5V blower | [`Blower_5015.step`](Blower_5015.step) | Purchased `50 x 50 x 15 mm` 5V 3-pin blower STEP reference (CORE One / XL+). Local thickness along `Y` (`0..15 mm`), circular intake at `Y = 15 mm`, outlet snout along `+Z`. Placed in [`../cooling_5015/Nextruder_5015_Assembly.step`](../cooling_5015/Nextruder_5015_Assembly.step) and [`../cooling_5015_right/Nextruder_5015_Right_Assembly.step`](../cooling_5015_right/Nextruder_5015_Right_Assembly.step) in Sovol Zero world coordinates. |
| Nextruder core | [`nextruder.step`](nextruder.step) | Heatsink, extruder, fans, and the rest of the Nextruder core in Sovol Zero world coordinates, without the PCB, rear cover, X-carriage mount, or `5015` part cooling. |
| Nextruder nozzle | [`nextruder_nozzle.step`](nextruder_nozzle.step) | Prusa Nextruder nozzle, heaterblock, and heatbreak tube assembly (nozzle axis along local `+Z`, tip at `Z = -5.50 mm`, heaterblock toward `-X`). Placed in `03_Prusa_Nextruder_Core` inside `Sovol_Zero_Nextruder_Assembly_Example.step`. |
| `can-loveboard v1` PCB | [`../../hardware/v1/bom/can-loveboard_v1.step`](../../hardware/v1/bom/can-loveboard_v1.step) | KiCad 3D board + component assembly in its own frame. Placed at `PCB_OFFSET` in [`nextruder.py`](nextruder.py) to match the legacy Sovol Zero assembly. |
| Modified rear cover | [`../C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step`](../C1L_PRINTHEAD_COVER_REAR_E1_v5_can_loveboard.step) | Modified Prusa rear printhead cover in its own frame. Placed at `REAR_COVER_OFFSET` in [`nextruder.py`](nextruder.py) to match the legacy Sovol Zero assembly. |

Render the blower reference STEP to PNG with:
`.venv\Scripts\python -m cad.render cad\references\Blower_5015.step cad\references\renders\Blower_5015.png --title "Blower 5015 reference"`
which writes [`renders/Blower_5015.png`](renders/Blower_5015.png).

[`nextruder.py`](nextruder.py) composes the Nextruder from `nextruder.step`, the
`can-loveboard v1` PCB, and the modified rear cover, placing the latter two with
the exact legacy world offsets. It also prepares the coloured render parts used
by the integration assemblies. The integration STEPs keep the full assembly; the
PNG render drops only the tiny PCB components that are invisible at assembly
scale.
