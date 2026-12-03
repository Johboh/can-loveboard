# Parametric CAD Rules (build123d)

## Stack & Conventions
- Use `build123d` (Builder mode: `with BuildPart()`, `with BuildSketch()`, `with BuildLine()`) exclusively. Never mix `cadquery` methods (`.workplane()`, `.faces(">Z")`).
- All units are millimeters (`MM = 1` is default).
- Define all user-tunable dimensions, tolerances, bolt pitches, and angles as typed constants at the top of the file.

## Geometry & Topology Selectors
- **Planes & Positioning:** Use `Plane.XY`, `Plane.XZ`, `Plane.YZ`, `plane.offset(d)`, and `Pos(x, y, z) * Rot(rx, ry, rz)`.
- **Selectors:** Filter and sort topology via `.faces()`, `.edges()`, `.vertices()` chained with `.filter_by(Axis.Z)`, `.sort_by(Axis.Z)`, or `.group_by(Axis.Z)[-1]`.
- **Ducts & Hollowing:** Create transitions with `loft()` across ordered `BuildSketch` profiles. Hollow solids using `offset(amount=-wall_thickness, openings=[...])` or by subtracting an inner lofted core (`mode=Mode.SUBTRACT`).
- **Fillets:** Apply `fillet()` and `chamfer()` last. Always guard edge radii so they cannot exceed `wall_thickness * 0.45` or cause OpenCASCADE kernel failures.

## Output & Verification Pipeline
- Every part script must export to `exports/` and render an isometric preview to `renders/`:
  - `export_step(part, "exports/<part_name>.step")`
  - `export_stl(part, "exports/<part_name>.stl", tolerance=0.005)`
  - Export an isometric SVG using `part.drawing_view(...)` and `ExportSVG` so you can inspect the geometry visually.
- After editing a script, run `.venv/bin/python parts/<part_name>.py`, verify zero exceptions, and inspect the generated SVG before finishing.
