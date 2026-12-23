"""Draw the two workflow figures as vector PDFs with ReportLab."""
from pathlib import Path

import reportlab
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent
FONTS = Path(reportlab.__file__).with_name("fonts")
pdfmetrics.registerFont(TTFont("Vera", str(FONTS / "Vera.ttf")))
pdfmetrics.registerFont(TTFont("VeraBold", str(FONTS / "VeraBd.ttf")))
INK, LINE = "#132f45", "#3e586e"
BLUE, GREY, GOLD, TEAL = "#eaf3fb", "#f3f6f8", "#fdf0de", "#e2f2ee"


def label(c, x, y, value, size=8.5, bold=False, color=INK):
    c.setFillColor(HexColor(color))
    c.setFont("VeraBold" if bold else "Vera", size)
    c.drawCentredString(x, y - size * 0.34, value)


def node(c, x, y, w, h, title, detail="", fill=GREY):
    c.setFillColor(HexColor(fill))
    c.setStrokeColor(HexColor(LINE))
    c.setLineWidth(0.8)
    c.roundRect(x-w/2, y-h/2, w, h, 4, fill=1, stroke=1)
    label(c, x, y+5.5 if detail else y, title, 9, True)
    if detail:
        label(c, x, y-6, detail, 8.2)


def decision(c, x, y, title):
    p = c.beginPath()
    p.moveTo(x-43, y)
    p.lineTo(x, y+17)
    p.lineTo(x+43, y)
    p.lineTo(x, y-17)
    p.close()
    c.setFillColor(HexColor(GOLD))
    c.setStrokeColor(HexColor(LINE))
    c.drawPath(p, fill=1, stroke=1)
    label(c, x, y, title, 8.5, True)


def arrow(c, *points):
    c.setStrokeColor(HexColor(LINE))
    c.setFillColor(HexColor(LINE))
    c.setLineWidth(1)
    c.setLineJoin(1)
    p = c.beginPath()
    p.moveTo(*points[0])
    for pt in points[1:]:
        p.lineTo(*pt)
    c.drawPath(p)
    x, y = points[-1]
    dx, dy = x-points[-2][0], y-points[-2][1]
    length = (dx*dx + dy*dy)**0.5
    dx, dy = dx/length, dy/length
    p = c.beginPath()
    p.moveTo(x, y)
    for side in (-2.5, 2.5):
        p.lineTo(x-5*dx-side*dy, y-5*dy+side*dx)
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def control():
    c = Canvas(str(ROOT/"request-flow.pdf"), pagesize=(249, 192), invariant=True, initialFontName="Vera")
    c.setTitle("Cortex request flow and the tool permission decision")
    node(c, 46, 174, 88, 29, "User request", "Typed or spoken", BLUE)
    node(c, 165, 174, 95, 29, "Call model", "Prompt and context", BLUE)
    arrow(c, (90,174), (117,174))
    decision(c, 165, 123, "Tool call?")
    arrow(c, (165,159), (165,140))
    node(c, 46, 123, 88, 26, "Show reply", fill=TEAL)
    arrow(c, (122,123), (90,123))
    label(c, 106, 130, "No", 8)
    decision(c, 165, 69, "Allowed?")
    arrow(c, (165,106), (165,86))
    label(c, 177, 96, "Yes", 8)
    node(c, 46, 69, 88, 29, "Block action", "Return reason", GOLD)
    arrow(c, (122,69), (90,69))
    label(c, 106, 76, "No", 8)
    node(c, 165, 18, 95, 29, "Run tool", "On the desktop", TEAL)
    arrow(c, (165,52), (165,33))
    label(c, 177, 43, "Yes", 8)
    arrow(c, (213,18), (239,18), (239,174), (213,174))
    c.saveState()
    c.translate(228, 96)
    c.rotate(90)
    label(c, 0, 0, "Return tool result", 8.5, True)
    c.restoreState()
    c.save()


def comparison():
    c = Canvas(str(ROOT/"expense-flow.pdf"), pagesize=(510, 115), invariant=True, initialFontName="Vera")
    c.setTitle("Matched routes for a refund of 750 cents")
    for x, name in [(53,"Source file"), (179,"Computation"), (311,"Observed handoff"), (451,"Output check")]:
        label(c, x, 108, name, 9.2, True)
    node(c, 53, 49, 102, 39, "Read three rows", "3 IDs, 3 amounts", BLUE)
    arrow(c, (104,49), (115,49), (115,77), (125,77))
    arrow(c, (104,49), (115,49), (115,21), (125,21))
    node(c, 179, 77, 107, 35, "Pass rows first", "Defer addition")
    node(c, 179, 21, 107, 35, "Add on device", "1250 - 750 + 3000")
    arrow(c, (233,77), (251,77))
    arrow(c, (233,21), (251,21))
    node(c, 311, 77, 119, 35, "Full rows", "3 IDs in 96 bytes", GOLD)
    node(c, 311, 21, 119, 35, "Only the total", "0 IDs in 4 bytes", TEAL)
    arrow(c, (371,77), (392,77))
    arrow(c, (371,21), (392,21))
    node(c, 451, 77, 116, 35, "Add and save", "Read back 3500 cents")
    node(c, 451, 21, 116, 35, "Save the total", "Read back 3500 cents")
    c.save()


if __name__ == "__main__":
    control()
    comparison()
