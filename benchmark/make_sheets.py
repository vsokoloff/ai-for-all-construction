"""Build the benchmark PDFs and their reference quantities from metric geometry."""

import csv
import math
from pathlib import Path

from reportlab.lib import colors
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
SCALE = 25  # PDF points per metre
ORIGIN = (70, 145)
INK = colors.HexColor("#182830")
BLUE = colors.HexColor("#116987")
ORANGE = colors.HexColor("#a85727")

# Each row specifies the outline width and height, the two shaded area shapes,
# the two paths, and the horizontal positions of door and window symbols.
SHEETS = {
    "P": (13, 8, (4, 3, 0, 0), (4, 3, 0, 0), (4, 0), (5, 0, 0),
          (1, 3, 6, 11), (2, 5, 8, 10)),
    "S1": (14, 8, (5, 4, 0, 0), (5, 3, 0, 0), (6, 0), (9, 0, 0),
           (1, 3.5, 7, 10, 12.5), (2, 5, 9, 12)),
    "S2": (14, 8, (4.5, 4, 0, 0), (5.5, 3.5, 0, 0), (6.5, 0), (8.5, 0, 0),
           (1, 3.5, 7, 10, 12.5), (1.5, 4, 7, 10, 12.5)),
    "C1": (16, 10, (6, 5, 2, 2), (6, 4, 2, 1.5), (8, 2), (5, 3, 4),
           (1, 3.5, 6, 8.5, 11, 13.5, 15), (1.5, 4.5, 7.5, 10.5, 13.5)),
    "C2": (16, 10, (6.5, 5, 2.5, 1.5), (5.5, 4, 1.5, 2), (8.5, 2), (5.5, 3, 3.5),
           (1, 3, 5.5, 8, 10.5, 13, 15), (1.5, 4, 6.5, 9, 11.5, 14)),
}
TASKS = (
    ("D", "count", "ea", "Door symbols on the bottom exterior wall"),
    ("W", "count", "ea", "Window symbols on the top exterior wall"),
    ("L1", "length", "m", "Full centerline of solid blue path L1"),
    ("L2", "length", "m", "Full centerline of dashed orange path L2"),
    ("A1", "area", "m2", "Shaded floor area labeled A1"),
    ("A2", "area", "m2", "Shaded floor area labeled A2"),
)


def polygon(x, y, shape):
    width, height, cut_width, cut_height = shape
    points = [(x, y), (x + width, y)]
    if cut_width:
        points += [(x + width, y + height - cut_height),
                   (x + width - cut_width, y + height - cut_height),
                   (x + width - cut_width, y + height)]
    else:
        points.append((x + width, y + height))
    return points + [(x, y + height)]


def area(points):
    edges = zip(points, points[1:] + points[:1])
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in edges)) / 2


def length(points):
    return sum(math.dist(start, end) for start, end in zip(points, points[1:]))


def project(point):
    return tuple(origin + value * SCALE for origin, value in zip(ORIGIN, point))


def draw_polyline(pdf, points, color, width, *, dashed=False, fill=None):
    path = pdf.beginPath()
    path.moveTo(*project(points[0]))
    for point in points[1:]:
        path.lineTo(*project(point))
    pdf.setLineWidth(width)
    pdf.setStrokeColor(color)
    pdf.setDash([5, 3] if dashed else [])
    if fill:
        path.close()
        pdf.setFillColor(fill)
    pdf.drawPath(path, fill=bool(fill))
    pdf.setDash([])


def label(pdf, x, y, value, size=10, color=INK, *, bold=False):
    pdf.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    pdf.setFillColor(color)
    pdf.drawString(x, y, value)


def door(pdf, x, y):
    pdf.setStrokeColor(colors.white)
    pdf.setLineWidth(5)
    pdf.line(x, y, x + 15, y)
    pdf.setStrokeColor(INK)
    pdf.setLineWidth(0.9)
    pdf.line(x, y, x, y + 15)
    pdf.arc(x - 15, y - 15, x + 15, y + 15, 0, 90)


def window(pdf, x, y):
    pdf.setStrokeColor(colors.white)
    pdf.setLineWidth(5)
    pdf.line(x - 9, y, x + 9, y)
    pdf.setStrokeColor(INK)
    pdf.setLineWidth(0.8)
    pdf.rect(x - 9, y - 2, 18, 4)
    pdf.line(x - 9, y, x + 9, y)


def build_sheet(sheet, params):
    width, height, shape1, shape2, path1, path2, doors, windows = params
    areas = [polygon(1.2, 1.3, shape1), polygon(width - 6.8, 1.3, shape2)]
    leg1, lift1 = path1
    leg2, lift2, tail2 = path2
    y = height - 2.8
    routes = [[(1.2, y), (1.2 + leg1, y)], [(1.8, height - 0.6), (1.8 + leg2, height - 0.6)]]
    if lift1:
        routes[0].append((1.2 + leg1, y + lift1))
    if lift2:
        routes[1].append((1.8 + leg2, height - 0.6 - lift2))
    if tail2:
        routes[1].append((1.8 + leg2 + tail2, height - 0.6 - lift2))
    values = [len(doors), len(windows), *map(length, routes), *map(area, areas)]

    pdf = canvas.Canvas(str(HERE / "sheets" / f"{sheet}.pdf"), pagesize=(792, 612), invariant=1)
    pdf.setTitle(f"Quantity takeoff benchmark | {sheet}")
    label(pdf, 48, 565, "QUANTITY TAKEOFF BENCHMARK", 13, BLUE, bold=True)
    label(pdf, 48, 530, f"Floor plan {sheet}", 30, bold=True)
    label(pdf, 49, 509, "Synthetic architectural drawing  /  Calibrate with the scale bar", 11)
    border = [(0, 0), (width, 0), (width, height), (0, height), (0, 0)]
    draw_polyline(pdf, border, INK, 4)
    for x in doors:
        door(pdf, *project((x, 0)))
    for x in windows:
        window(pdf, *project((x, height)))
    for i, (points, fill) in enumerate(zip(areas, ["#d7edf1", "#e5e8f4"]), 1):
        draw_polyline(pdf, points, INK, 1, fill=colors.HexColor(fill))
        label(pdf, *project((points[0][0] + 0.4, points[0][1] + 0.45)), f"A{i}", 12, bold=True)
    draw_polyline(pdf, routes[0], BLUE, 2.4)
    draw_polyline(pdf, routes[1], ORANGE, 2.4, dashed=True)
    for i, (points, color) in enumerate(zip(routes, [BLUE, ORANGE]), 1):
        x, p_y = project(points[0])
        label(pdf, x, p_y - 13, f"L{i}", 10, color, bold=True)

    pdf.setStrokeColor(INK)
    pdf.setLineWidth(1)
    pdf.line(70, 107, 70 + 5 * SCALE, 107)
    for x in (70, 70 + 5 * SCALE):
        pdf.line(x, 103, x, 111)
    label(pdf, 69, 89, "0")
    label(pdf, 70 + 5 * SCALE - 12, 89, "5 m")
    label(pdf, 550, 408, "MEASUREMENT LEGEND", 11, bold=True)
    door(pdf, 551, 380)
    label(pdf, 578, 382, "D  |  Door symbol", 10)
    window(pdf, 560, 351)
    label(pdf, 578, 348, "W  |  Window symbol", 10)
    for offset, text, color in [
        (0, "L1  |  Solid blue centerline", BLUE),
        (24, "L2  |  Dashed orange centerline", ORANGE),
        (48, "A1  |  Shaded area A1", INK),
        (72, "A2  |  Shaded area A2", INK),
    ]:
        label(pdf, 550, 315 - offset, text, 10, color)
    label(pdf, 550, 197, "Measure paths from end to end.", 9)
    label(pdf, 550, 181, "Measure only the shaded polygons.", 9)
    label(pdf, 550, 165, "Use the exterior symbols for counts.", 9)
    label(pdf, 48, 42, "CMSC 13000 / AI FOR ALL  ·  CLASSROOM TEST FIXTURE", 9)
    label(pdf, 707, 42, sheet, 10, bold=True)
    pdf.save()
    return [
        {"sheet": sheet, "task": task, "type": kind, "unit": unit, "reference": round(value, 8)}
        for (task, kind, unit, _), value in zip(TASKS, values, strict=True)
    ]


def main():
    for directory in ("sheets", "key"):
        (HERE / directory).mkdir(exist_ok=True)
    rows = [row for sheet, params in SHEETS.items() for row in build_sheet(sheet, params)]
    with (HERE / "key" / "answer-key.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
