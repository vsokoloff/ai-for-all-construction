"""Render the report Markdown to a paginated PDF using ReportLab."""

import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Table, TableStyle

HERE = Path(__file__).resolve().parent
INK = colors.HexColor("#182830")
ACCENT = colors.HexColor("#145a70")
MUTED = colors.HexColor("#46616c")
RULE = colors.HexColor("#ccdadd")
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=24, leading=26,
                       textColor=INK, spaceAfter=13)
SECTION = ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=16, leading=19,
                         textColor=ACCENT, spaceBefore=9, spaceAfter=7, keepWithNext=True)
SUBHEAD = ParagraphStyle("subhead", fontName="Helvetica-Bold", fontSize=11, leading=14,
                         textColor=INK, spaceBefore=5, spaceAfter=4, keepWithNext=True)
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=10.8, leading=15.4,
                      textColor=INK, spaceAfter=9, alignment=TA_LEFT)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=9.5, leading=12.5, spaceAfter=0)
CAPTION = ParagraphStyle("caption", parent=BODY, textColor=MUTED, fontSize=8.4,
                         leading=10.5, spaceBefore=3, spaceAfter=8)
REFERENCE = ParagraphStyle("reference", parent=BODY, fontSize=10.2, leading=14.2, spaceAfter=7)
FIGURE = re.compile(r"!\[(.+)\]\(([^\n)]+)\)")


def markup(value):
    value = escape(value)
    value = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<link href="\2" color="#145a70"><u>\1</u></link>', value)
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", value)


def table(lines):
    rows = [line.strip("|").split("|") for line in lines]
    del rows[1]
    cells = [[Paragraph(markup(value.strip()), CELL) for value in row] for row in rows]
    widths = [96, 404] if len(rows[0]) == 2 else [155, 84, 87, 84, 90]
    result = Table(cells, colWidths=widths, repeatRows=1, hAlign="LEFT")
    result.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e0edf0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f7f8")]),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, RULE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    result.spaceAfter = 10
    return result


def story(text):
    for block in re.split(r"\n\s*\n", text.strip()):
        if block == "<!-- pagebreak -->":
            yield PageBreak()
        elif figure := FIGURE.fullmatch(block):
            caption, name = figure.groups()
            path = HERE / name
            width, height = ImageReader(str(path)).getSize()
            yield KeepTogether([
                Image(str(path), width=500, height=height * 500 / width, hAlign="LEFT"),
                Paragraph(markup(caption), CAPTION),
            ])
        elif block.startswith("|"):
            yield table(block.splitlines())
        elif block.startswith("#"):
            heading, _, title = block.partition(" ")
            yield Paragraph(markup(title), {"#": TITLE, "##": SECTION, "###": SUBHEAD}[heading])
        elif re.match(r"^\d+\. ", block):
            for source in block.splitlines():
                yield Paragraph(markup(source), REFERENCE)
        else:
            yield Paragraph("<br/>".join(markup(line.strip()) for line in block.splitlines()), BODY)


def footer(pdf, document):
    pdf.setStrokeColor(RULE)
    pdf.line(52, 42, 560, 42)
    pdf.setFillColor(MUTED)
    pdf.setFont("Helvetica", 8.5)
    pdf.drawString(52, 28, "CMSC 13000  /  AI for All")
    pdf.drawRightString(560, 28, str(document.page))


if __name__ == "__main__":
    source = (HERE / "report.md").read_text()
    title = source.splitlines()[0].removeprefix("# ")
    report = SimpleDocTemplate(str(HERE / "report.pdf"), pagesize=letter, leftMargin=52,
                               rightMargin=52, topMargin=44, bottomMargin=52,
                               title=title,
                               author="Felix Vogel, Veronica Sokoloff Cortes, Samih Sawiris")
    report.build(list(story(source)), onFirstPage=footer, onLaterPages=footer)
