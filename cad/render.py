"""Solid, black-outlined, multi-view SVG renderer for build123d shapes.

Each tessellated triangle is filled with the part colour (painter's algorithm,
far to near) and the hidden-line-removed visible edges are drawn on top in
black.  Several views are placed side by side in one SVG; each part in an
assembly can have its own colour.  Set ``shaded=True`` for flat directional
shading instead of uniform fills.

This keeps the technical black-outline look of the old ``ExportSVG`` drawings
while giving the parts solid, readable colours.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from build123d import Compound, Drawing, Shape, Vector
from OCP.BRepTools import BRepTools

Color = tuple[float, float, float]
View = tuple[str, tuple[float, float, float]]

# Shared component palette so the same part keeps its colour in every render.
PART_COLORS: dict[str, Color] = {
    "blue": (0.30, 0.50, 0.75),
    "orange": (0.95, 0.52, 0.12),
    "teal": (0.12, 0.62, 0.62),
    "purple": (0.55, 0.35, 0.75),
    "green": (0.30, 0.65, 0.35),
    "gray": (0.55, 0.56, 0.58),
    "steel": (0.55, 0.62, 0.70),
    "red": (0.82, 0.30, 0.30),
}

# The first view is the isometric direction used by the previous SVG renders.
DEFAULT_VIEWS: tuple[View, ...] = (
    ("Isometric", (1.0, -1.0, 1.0)),
    ("Front-right", (-1.0, -1.0, 1.0)),
    ("Rear-left", (1.0, 1.0, 1.0)),
)

AMBIENT: float = 0.42
SHADE_LEVELS: int = 32
DEFAULT_LINE_WEIGHT: float = 0.22


@dataclass(frozen=True)
class RenderPart:
    """One coloured component in a render.

    ``tolerance`` / ``angular_tolerance`` override the render-wide tessellation
    settings for this component.  Large reference assemblies can use a coarser
    mesh while the printed parts stay smooth.
    """

    shape: Shape
    color: Color
    label: str = ""
    tolerance: float | None = None
    angular_tolerance: float | None = None


def _fmt(value: float) -> str:
    """Compact SVG number (0.01 mm precision)."""

    text = f"{value:.2f}"
    if text in ("-0.00", "0.00"):
        return "0"
    text = text.rstrip("0").rstrip(".")
    return text or "0"


def _hex(color: Color) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c * 255))):02x}" for c in color)


def _shade(color: Color, amount: float) -> str:
    return _hex(tuple(max(0.0, min(1.0, c * amount)) for c in color))


def _view_basis(
    look_from: tuple[float, float, float],
) -> tuple[Vector, Vector, Vector]:
    view = Vector(look_from).normalized()
    up = Vector((0.0, 0.0, 1.0))
    right = up.cross(view)
    if right.length < 1e-9:  # looking straight down: pick a stable right axis
        right = Vector((1.0, 0.0, 0.0))
    right = right.normalized()
    screen_up = view.cross(right)
    return view, right, screen_up


def _edge_points(edge) -> tuple[list[tuple[float, float]], bool]:
    """Sample a projected edge into 2D points and report whether it closes."""

    length = edge.length
    if length < 1e-9:
        return [], False
    geometry = edge.geom_type.name
    if geometry == "LINE":
        count = 1
    else:
        count = max(4, min(96, int(length / 0.6) + 1))
    points = [edge.position_at(i / count) for i in range(count + 1)]
    xy = [(point.X, point.Y) for point in points]
    closed = math.hypot(xy[0][0] - xy[-1][0], xy[0][1] - xy[-1][1]) < 1e-6
    return xy, closed


def _polygon_path(points: Sequence[tuple[float, float]]) -> str:
    if len(points) < 3:
        return ""
    x0, y0 = points[0]
    commands = [f"M{_fmt(x0)} {_fmt(y0)}"]
    for x, y in points[1:]:
        commands.append(f"l{_fmt(x - x0)} {_fmt(y - y0)}")
        x0, y0 = x, y
    commands.append("z")
    return "".join(commands)


def _polyline_path(
    points: Sequence[tuple[float, float]], closed: bool
) -> str:
    if len(points) < 2:
        return ""
    x0, y0 = points[0]
    commands = [f"M{_fmt(x0)} {_fmt(y0)}"]
    for x, y in points[1:]:
        commands.append(f"L{_fmt(x)} {_fmt(y)}")
    if closed:
        commands.append("Z")
    return "".join(commands)


def _legend_width(parts: Sequence[RenderPart], font_size: float) -> float:
    char_width = font_size * 0.55
    return sum(3.6 + 2.0 + len(part.label) * char_width + 7.0 for part in parts)


def render_svg(
    parts: Sequence[RenderPart],
    path: str | Path,
    *,
    views: Sequence[View] = DEFAULT_VIEWS,
    title: str | None = None,
    legend: bool = True,
    tolerance: float = 0.5,
    angular_tolerance: float = 0.5,
    line_weight: float = DEFAULT_LINE_WEIGHT,
    fill_stroke: float = 0.4,
    background: str = "#ffffff",
    margin: float = 5.0,
    padding: float = 5.0,
    gap: float = 7.0,
    font_size: float = 3.2,
    shaded: bool = False,
) -> Path:
    """Render *parts* into a single multi-view SVG at *path*."""

    parts = list(parts)
    if not parts:
        raise ValueError("render_svg requires at least one part")

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    # Tessellate once per part.  build123d caches the mesh on the shape, so the
    # first call fixes the resolution.
    meshes: list[tuple[RenderPart, list[Vector], list[tuple[int, int, int]]]] = []
    for part in parts:
        # A previous STL export may have left a very fine triangulation on the
        # shape.  Drop it so the render uses the coarse preview mesh.
        BRepTools.Clean_s(part.shape.wrapped)
        part_tolerance = (
            part.tolerance if part.tolerance is not None else tolerance
        )
        part_angular = (
            part.angular_tolerance
            if part.angular_tolerance is not None
            else angular_tolerance
        )
        vertices, triangles = part.shape.tessellate(part_tolerance, part_angular)
        meshes.append((part, vertices, triangles))

    combined = Compound(children=[part.shape for part in parts])

    view_title_height = font_size * 1.8
    title_height = font_size * 2.0 if title else 0.0
    legend_height = font_size * 2.4 if legend and len(parts) > 1 else 0.0

    rendered_views: list[dict] = []
    for view_title, look_from in views:
        view, right, screen_up = _view_basis(look_from)
        light = (view * 0.9 + right * 0.35 + screen_up * 0.55).normalized()

        drawing = Drawing(
            combined, look_at=(0, 0, 0), look_from=look_from, with_hidden=False
        )

        triangles_out: list[tuple[float, str, list[tuple[float, float]]]] = []
        min_x = min_y = math.inf
        max_x = max_y = -math.inf

        for part, vertices, triangles in meshes:
            projected = [
                (vertex.dot(right), vertex.dot(screen_up), vertex.dot(view))
                for vertex in vertices
            ]
            for index_a, index_b, index_c in triangles:
                a = vertices[index_a]
                b = vertices[index_b]
                c = vertices[index_c]
                normal = (b - a).cross(c - a)
                if normal.length < 1e-12:
                    continue
                normal = normal.normalized()
                # build123d's tessellation uses a consistent outward winding,
                # so dropping back faces leaves disjoint front-facing regions.
                if normal.dot(view) <= 0.0:
                    continue
                if shaded:
                    diffuse = normal.dot(light)
                    if diffuse < 0.0:
                        diffuse = 0.0
                    level = round(
                        (AMBIENT + (1.0 - AMBIENT) * diffuse) * SHADE_LEVELS
                    )
                    level = max(1, min(SHADE_LEVELS, level))
                    color = _shade(part.color, level / SHADE_LEVELS)
                else:
                    color = _hex(part.color)

                pa = projected[index_a]
                pb = projected[index_b]
                pc = projected[index_c]
                depth = (pa[2] + pb[2] + pc[2]) / 3.0
                polygon = [(pa[0], pa[1]), (pb[0], pb[1]), (pc[0], pc[1])]
                triangles_out.append((depth, color, polygon))
                for x, y in polygon:
                    min_x = min(min_x, x)
                    max_x = max(max_x, x)
                    min_y = min(min_y, y)
                    max_y = max(max_y, y)

        outline_paths: list[str] = []
        for edge in drawing.visible_lines.edges():
            points, closed = _edge_points(edge)
            if not points:
                continue
            for x, y in points:
                min_x = min(min_x, x)
                max_x = max(max_x, x)
                min_y = min(min_y, y)
                max_y = max(max_y, y)
            outline_paths.append(_polyline_path(points, closed))

        triangles_out.sort(key=lambda item: item[0])
        runs: list[tuple[str, list[str]]] = []
        for _, color, polygon in triangles_out:
            polygon_path = _polygon_path(polygon)
            if not polygon_path:
                continue
            if runs and runs[-1][0] == color:
                runs[-1][1].append(polygon_path)
            else:
                runs.append((color, [polygon_path]))

        rendered_views.append(
            {
                "title": view_title,
                "min_x": min_x,
                "max_x": max_x,
                "min_y": min_y,
                "max_y": max_y,
                "runs": runs,
                "outlines": "".join(outline_paths),
            }
        )

    max_width = max(view["max_x"] - view["min_x"] for view in rendered_views)
    max_height = max(view["max_y"] - view["min_y"] for view in rendered_views)
    cell_width = max_width + 2.0 * padding
    cell_height = max_height + 2.0 * padding

    total_width = (
        2.0 * margin
        + len(rendered_views) * cell_width
        + (len(rendered_views) - 1) * gap
    )
    content_top = margin + title_height + view_title_height
    total_height = (
        content_top
        + cell_height
        + (legend_height if legend_height else 0.0)
        + margin
    )

    svg: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{_fmt(total_width)}mm" height="{_fmt(total_height)}mm" '
            f'viewBox="0 0 {_fmt(total_width)} {_fmt(total_height)}">'
        ),
        f'<rect x="0" y="0" width="{_fmt(total_width)}" '
        f'height="{_fmt(total_height)}" fill="{background}"/>',
    ]

    if title:
        svg.append(
            f'<text x="{_fmt(total_width / 2)}" '
            f'y="{_fmt(margin + font_size * 1.2)}" '
            f'text-anchor="middle" font-family="sans-serif" '
            f'font-size="{_fmt(font_size * 1.25)}" font-weight="600" '
            f'fill="#111111">{title}</text>'
        )

    for index, view in enumerate(rendered_views):
        cell_x = margin + index * (cell_width + gap)
        view_width = view["max_x"] - view["min_x"]
        view_height = view["max_y"] - view["min_y"]
        translate_x = (
            cell_x + padding + (max_width - view_width) / 2.0 - view["min_x"]
        )
        translate_y = (
            content_top
            + padding
            + (max_height - view_height) / 2.0
            + view["max_y"]
        )

        svg.append(
            f'<text x="{_fmt(cell_x + cell_width / 2)}" '
            f'y="{_fmt(content_top - font_size * 0.55)}" '
            f'text-anchor="middle" font-family="sans-serif" '
            f'font-size="{_fmt(font_size)}" fill="#222222">'
            f"{view['title']}</text>"
        )
        svg.append(
            f'<g transform="translate({_fmt(translate_x)} {_fmt(translate_y)}) '
            f'scale(1 -1)">'
        )
        for color, polygon_paths in view["runs"]:
            svg.append(
                f'<path d="{"".join(polygon_paths)}" fill="{color}" '
                f'fill-rule="nonzero" stroke="{color}" '
                f'stroke-width="{_fmt(fill_stroke)}" stroke-linejoin="round"/>'
            )
        if view["outlines"]:
            svg.append(
                f'<path d="{view["outlines"]}" fill="none" stroke="#111111" '
                f'stroke-width="{_fmt(line_weight)}" stroke-linecap="round" '
                f'stroke-linejoin="round"/>'
            )
        svg.append("</g>")

    if legend_height:
        legend_y = content_top + cell_height + font_size * 0.4
        total_legend_width = _legend_width(parts, font_size)
        legend_x = (total_width - total_legend_width) / 2.0
        for part in parts:
            svg.append(
                f'<rect x="{_fmt(legend_x)}" y="{_fmt(legend_y)}" '
                f'width="3.6" height="3.6" fill="{_hex(part.color)}" '
                f'stroke="#111111" stroke-width="0.15"/>'
            )
            legend_x += 5.6
            if part.label:
                svg.append(
                    f'<text x="{_fmt(legend_x)}" '
                    f'y="{_fmt(legend_y + font_size * 1.0)}" '
                    f'font-family="sans-serif" font-size="{_fmt(font_size)}" '
                    f'fill="#222222">{part.label}</text>'
                )
                legend_x += len(part.label) * font_size * 0.55 + 7.0
            else:
                legend_x += 7.0

    svg.append("</svg>")
    path.write_text("\n".join(svg), encoding="utf-8")
    return path
