#!/usr/bin/env python3
"""Build the printable PDF for The Charge Is Leaking from its Markdown sheets.

The Markdown files are the source of truth; rerun this script after editing them:

    python3 tabletop/charge-is-leaking/generate_pdf.py

Requires reportlab. fontTools is optional; without it (or without network
access for the font download) the PDF falls back to Helvetica.
"""

import re
import urllib.request
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import (
    KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
    TableStyle,
)

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "The_Charge_Is_Leaking_Sheets.pdf"
SHEETS = [
    "README.md", "mechanics.md", "dm-sheet.md",
    "player-field-tech.md", "player-office.md",
]
REPO_URL = "https://github.com/M3GA-MAK3R/trades-field-kit/blob/main/"

# Palette shared with generate_umbrella_pdf.py
TEXT = HexColor("#28251D")
TEXT_MUTED = HexColor("#7A7974")
BORDER = HexColor("#D4D1CA")
SURFACE = HexColor("#F3F1EC")
PRIMARY = HexColor("#01696F")
WARNING = HexColor("#964219")
SHEET_COLORS = ["#1B474D", "#01696F", "#A84B2F", "#437A22", "#006494"]


def register_fonts():
    """Instance Inter at 400/700 from the Google Fonts variable file."""
    font_dir = Path("/tmp/fonts")
    font_dir.mkdir(exist_ok=True)
    variable = font_dir / "Inter.ttf"
    url = ("https://github.com/google/fonts/raw/main/ofl/inter/"
           "Inter%5Bopsz%2Cwght%5D.ttf")
    try:
        if not variable.exists():
            urllib.request.urlretrieve(url, str(variable))
        from fontTools.ttLib import TTFont as FTFont
        from fontTools.varLib.instancer import instantiateVariableFont
        for name, weight in (("TCIL-Regular", 400), ("TCIL-Bold", 700)):
            path = font_dir / f"{name}.ttf"
            if not path.exists():
                inst = instantiateVariableFont(
                    FTFont(str(variable)), {"wght": weight, "opsz": 14})
                style = "Bold" if weight == 700 else "Regular"
                inst["name"].setName(f"Inter-{style}", 6, 3, 1, 0x409)
                inst["name"].setName(f"Inter {style}", 4, 3, 1, 0x409)
                inst.save(str(path))
            pdfmetrics.registerFont(TTFont(name, str(path)))
        pdfmetrics.registerFontFamily(
            "TCIL", normal="TCIL-Regular", bold="TCIL-Bold",
            italic="TCIL-Regular", boldItalic="TCIL-Bold")
        return "TCIL-Regular", "TCIL-Bold"
    except Exception:
        return "Helvetica", "Helvetica-Bold"


BODY, BOLD = register_fonts()
MONO = "Courier"

STYLES = {
    "body": ParagraphStyle("body", fontName=BODY, fontSize=9.5, leading=13,
                           textColor=TEXT, spaceAfter=5),
    "cell": ParagraphStyle("cell", fontName=BODY, fontSize=8.5, leading=11,
                           textColor=TEXT),
    "head_cell": ParagraphStyle("head_cell", fontName=BOLD, fontSize=8.5,
                                leading=11, textColor=white),
    "h2": ParagraphStyle("h2", fontName=BOLD, fontSize=13, leading=16,
                         textColor=PRIMARY, spaceBefore=10, spaceAfter=5),
    "h3": ParagraphStyle("h3", fontName=BOLD, fontSize=10.5, leading=13,
                         textColor=TEXT, spaceBefore=8, spaceAfter=3),
    "title": ParagraphStyle("title", fontName=BOLD, fontSize=18, leading=22,
                            textColor=white),
    "quote": ParagraphStyle("quote", fontName=BODY, fontSize=9, leading=12.5,
                            textColor=WARNING),
    "bullet": ParagraphStyle("bullet", fontName=BODY, fontSize=9.5,
                             leading=13, textColor=TEXT, leftIndent=14,
                             bulletIndent=3, spaceAfter=2),
    "muted": ParagraphStyle("muted", fontName=BODY, fontSize=8.5, leading=11,
                            textColor=TEXT_MUTED, spaceAfter=6),
}


def inline(text, sheet_name=None):
    """Convert the Markdown inline subset used by the sheets to ReportLab markup."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("☐", "▢")
    text = re.sub(r"`([^`]+)`", rf"<font name='{MONO}'>\1</font>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)

    def link(match):
        label, target = match.group(1), match.group(2)
        if re.match(r"^https?://", target):
            return f"<link href='{target}' color='#01696F'><u>{label}</u></link>"
        if target.endswith(".md") and target in SHEETS:
            return f"<b>{label}</b>"
        resolved = (HERE / target).resolve().relative_to(HERE.parents[1])
        return (f"<link href='{REPO_URL}{resolved.as_posix()}' color='#01696F'>"
                f"<u>{label}</u></link>")

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def build_table(rows, width):
    header, body = rows[0], [r for r in rows[2:]]
    ncols = len(header)
    from reportlab.pdfbase.pdfmetrics import stringWidth

    def plain(cell):
        return re.sub(r"[*`]|\[([^\]]+)\]\([^)]+\)", r"\1", cell)

    min_widths, weights = [], []
    for i in range(ncols):
        cells = [plain(r[i]) if i < len(r) else "" for r in [header] + body]
        longest_word = max(
            (max(stringWidth(w, BOLD, 8.5), stringWidth(w, MONO, 8.5))
             for c in cells for w in c.split()),
            default=20)
        min_widths.append(longest_word + 12)
        filled = [c for c in cells[1:] if c]
        if not filled:
            weights.append(45)  # write-in column: leave room for handwriting
        else:
            weights.append(min(max(max(len(c) for c in cells), 6), 60))
    spare = max(width - sum(min_widths), 0)
    total = sum(weights)
    col_widths = [m + spare * w / total for m, w in zip(min_widths, weights)]
    scale = width / sum(col_widths)
    col_widths = [c * scale for c in col_widths]
    data = [[Paragraph(inline(c), STYLES["head_cell"]) for c in header]]
    blank_rows = []
    for idx, row in enumerate(body, start=1):
        row = row + [""] * (ncols - len(row))
        data.append([Paragraph(inline(c), STYLES["cell"]) for c in row[:ncols]])
        if any(c == "" for c in row[:ncols]):
            blank_rows.append(idx)
    table = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), PRIMARY),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), SURFACE))
    table.setStyle(TableStyle(style))
    if blank_rows:
        heights = [None] * len(data)
        for i in blank_rows:
            heights[i] = 26
        table._argH = heights
    return table


def title_band(text, color, width):
    band = Table([[Paragraph(inline(text), STYLES["title"])]], colWidths=[width])
    band.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor(color)),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
    ]))
    return band


def quote_box(text, width):
    box = Table([[Paragraph(inline(text), STYLES["quote"])]], colWidths=[width])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#FBF1EA")),
        ("LINEBEFORE", (0, 0), (0, -1), 3, WARNING),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return box


def render_sheet(path, color, width):
    lines = path.read_text().splitlines()
    story, para, i = [], [], 0
    group = []  # heading plus the next two blocks, kept on one page

    def close_group():
        nonlocal group
        if group:
            story.append(KeepTogether(group) if len(group) > 1 else group[0])
            group = []

    def add(flowable, spacer=False):
        if group:
            group.append(flowable)
            if spacer:
                group.append(Spacer(1, 6))
            if len([f for f in group if not isinstance(f, Spacer)]) >= 3:
                close_group()
        else:
            story.append(flowable)
            if spacer:
                story.append(Spacer(1, 6))

    def flush():
        nonlocal para
        if para:
            style = STYLES["muted"] if para[0].startswith("Fiction only") else STYLES["body"]
            add(Paragraph(inline(" ".join(para)), style))
            para = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            flush(); i += 1; continue
        if stripped.startswith("# "):
            flush(); story.append(title_band(stripped[2:], color, width))
            story.append(Spacer(1, 8)); i += 1; continue
        if stripped.startswith("## ") or stripped.startswith("### "):
            flush()
            level = "h2" if stripped.startswith("## ") else "h3"
            close_group()
            group.append(Paragraph(inline(stripped.lstrip("# ")), STYLES[level]))
            i += 1; continue
        if stripped.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            add(build_table(rows, width), spacer=True); continue
        if stripped.startswith(">"):
            flush(); quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip()); i += 1
            add(quote_box(" ".join(quote), width), spacer=True); continue
        bullet = re.match(r"^(-|\d+\.)\s+(.*)", stripped)
        if bullet:
            flush()
            marker = "•" if bullet.group(1) == "-" else bullet.group(1)
            text = [bullet.group(2)]
            i += 1
            while (i < len(lines) and lines[i].startswith("  ")
                   and lines[i].strip() and not re.match(r"^(-|\d+\.)\s", lines[i].strip())):
                text.append(lines[i].strip()); i += 1
            add(Paragraph(inline(" ".join(text)), STYLES["bullet"], bulletText=marker))
            continue
        para.append(stripped); i += 1
    flush()
    close_group()
    return story


class NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.setFont(BODY, 7)
            self.setFillColor(TEXT_MUTED)
            w, _ = letter
            self.drawString(0.6 * inch, 0.35 * inch,
                            "The Charge Is Leaking · Trades Field Kit tabletop one-shot")
            self.drawRightString(w - 0.6 * inch, 0.35 * inch,
                                 f"Page {self._pageNumber} of {total}")
            self.drawString(0.6 * inch, 0.22 * inch,
                            "Fiction, not field guidance. Real work follows docs/SAFETY.md, "
                            "employer procedures, and manufacturer documentation.")
            super().showPage()
        super().save()


def main():
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=letter,
        leftMargin=0.6 * inch, rightMargin=0.6 * inch,
        topMargin=0.55 * inch, bottomMargin=0.6 * inch,
        title="The Charge Is Leaking — Printable Sheets",
        author="Perplexity Computer",
        subject="Tabletop one-shot: mechanics, DM sheet, field tech and office templates",
    )
    width = doc.width
    story = []
    for index, name in enumerate(SHEETS):
        if index:
            story.append(PageBreak())
        story.extend(render_sheet(HERE / name, SHEET_COLORS[index], width))
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generated: {OUTPUT}")


if __name__ == "__main__":
    main()
