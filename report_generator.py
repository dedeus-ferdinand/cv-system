"""
Report PDF Generator — Converts System_Report_ES.md to a styled PDF.

Usage:
    python report_generator.py

Generates: System_Report_ES.pdf
"""

import re
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# ── Colors ────────────────────────────────────────────────────────────────────

BLUE_DARK = HexColor("#053561")
BLUE_MID = HexColor("#0073CF")
BLUE_LIGHT = HexColor("#E8F4FD")
GRAY_TEXT = HexColor("#333333")
GRAY_LIGHT = HexColor("#666666")
GRAY_BG = HexColor("#F5F5F5")
WHITE = white


# ── Styles ────────────────────────────────────────────────────────────────────

def get_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        "CoverTitle",
        fontName="Helvetica-Bold",
        fontSize=28,
        leading=34,
        textColor=BLUE_DARK,
        alignment=TA_LEFT,
        spaceAfter=8,
    ))

    styles.add(ParagraphStyle(
        "CoverSubtitle",
        fontName="Helvetica",
        fontSize=14,
        leading=20,
        textColor=BLUE_MID,
        alignment=TA_LEFT,
        spaceAfter=4,
    ))

    styles.add(ParagraphStyle(
        "CoverMeta",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=GRAY_LIGHT,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        "SectionTitle",
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=22,
        textColor=BLUE_DARK,
        spaceBefore=20,
        spaceAfter=10,
        borderWidth=0,
        borderPadding=0,
    ))

    styles.add(ParagraphStyle(
        "SubsectionTitle",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=BLUE_MID,
        spaceBefore=14,
        spaceAfter=6,
    ))

    styles.add(ParagraphStyle(
        "SubsubTitle",
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=14,
        textColor=BLUE_DARK,
        spaceBefore=10,
        spaceAfter=4,
    ))

    styles.add(ParagraphStyle(
        "BodyText2",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=GRAY_TEXT,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    ))

    styles.add(ParagraphStyle(
        "BulletItem",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=GRAY_TEXT,
        leftIndent=18,
        spaceAfter=4,
        bulletIndent=6,
    ))

    styles.add(ParagraphStyle(
        "BoldBody",
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=14,
        textColor=GRAY_TEXT,
        spaceAfter=4,
    ))

    styles.add(ParagraphStyle(
        "CodeBlock",
        fontName="Courier",
        fontSize=8,
        leading=11,
        textColor=GRAY_TEXT,
        leftIndent=12,
        spaceAfter=4,
        backColor=GRAY_BG,
    ))

    styles.add(ParagraphStyle(
        "TableHeader",
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=12,
        textColor=WHITE,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        "TableCell",
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        textColor=GRAY_TEXT,
        alignment=TA_LEFT,
    ))

    styles.add(ParagraphStyle(
        "Quote",
        fontName="Helvetica-Oblique",
        fontSize=10,
        leading=14,
        textColor=GRAY_LIGHT,
        leftIndent=20,
        rightIndent=20,
        spaceAfter=6,
        spaceBefore=4,
    ))

    styles.add(ParagraphStyle(
        "Emphasis",
        fontName="Helvetica-Oblique",
        fontSize=10,
        leading=14,
        textColor=GRAY_LIGHT,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    ))

    styles.add(ParagraphStyle(
        "Footer",
        fontName="Helvetica-Oblique",
        fontSize=8,
        leading=10,
        textColor=GRAY_LIGHT,
        alignment=TA_CENTER,
    ))

    return styles


# ── Markdown → Flowable Conversion ───────────────────────────────────────────

def clean_inline(text):
    """Convert inline markdown to reportlab XML tags."""
    # Bold + italic
    text = re.sub(r'\*\*\*(.+?)\*\*\*', r'<b><i>\1</i></b>', text)
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    # Italic with *
    text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
    # Inline code
    text = re.sub(r'`(.+?)`', r'<font face="Courier" size="9">\1</font>', text)
    return text


def parse_table(lines):
    """Parse markdown table lines into header + rows."""
    rows = []
    for line in lines:
        line = line.strip().strip("|")
        cells = [c.strip() for c in line.split("|")]
        rows.append(cells)
    # rows[0] = header, rows[1] = separator (---), rows[2:] = data
    if len(rows) < 3:
        return [], []
    header = rows[0]
    data = [r for r in rows[2:] if not all(c.strip("-") == "" for c in r)]
    return header, data


def build_table_flowable(header, data, styles):
    """Create a styled Table flowable."""
    col_count = len(header)
    page_width = A4[0] - 3.0 * cm  # available width

    # Build paragraph cells
    table_data = []
    header_row = [Paragraph(clean_inline(h), styles["TableHeader"]) for h in header]
    table_data.append(header_row)

    for row in data:
        # Pad row if needed
        while len(row) < col_count:
            row.append("")
        cells = [Paragraph(clean_inline(c), styles["TableCell"]) for c in row[:col_count]]
        table_data.append(cells)

    # Calculate column widths proportionally
    if col_count == 2:
        col_widths = [page_width * 0.35, page_width * 0.65]
    elif col_count == 3:
        col_widths = [page_width * 0.25, page_width * 0.40, page_width * 0.35]
    elif col_count == 4:
        col_widths = [page_width * 0.06, page_width * 0.24, page_width * 0.35, page_width * 0.35]
    elif col_count == 5:
        col_widths = [page_width * 0.05, page_width * 0.18, page_width * 0.27, page_width * 0.27, page_width * 0.23]
    else:
        col_widths = [page_width / col_count] * col_count

    t = Table(table_data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        # Header
        ("BACKGROUND", (0, 0), (-1, 0), BLUE_DARK),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 9),
        # Body
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("TEXTCOLOR", (0, 1), (-1, -1), GRAY_TEXT),
        # Alternating rows
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GRAY_BG]),
        # Grid
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#CCCCCC")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        # Padding
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def build_cover_page(styles):
    """Build the cover/title page elements."""
    elements = []
    elements.append(Spacer(1, 4 * cm))

    # Blue accent bar
    elements.append(HRFlowable(
        width="100%", thickness=3, color=BLUE_MID,
        spaceAfter=20, spaceBefore=0
    ))

    elements.append(Paragraph(
        "Sistema de Aplicaciones<br/>Laborales con IA",
        styles["CoverTitle"]
    ))
    elements.append(Spacer(1, 8))
    elements.append(Paragraph(
        "CVs y Cartas de Presentaci\u00f3n Personalizadas \u2014 C\u00f3mo Funciona",
        styles["CoverSubtitle"]
    ))

    elements.append(Spacer(1, 1.5 * cm))

    elements.append(HRFlowable(
        width="40%", thickness=1, color=BLUE_MID,
        spaceAfter=12, spaceBefore=0
    ))

    elements.append(Paragraph(
        "Documento de presentaci\u00f3n del sistema",
        styles["CoverMeta"]
    ))
    elements.append(Paragraph(
        "Febrero 2026",
        styles["CoverMeta"]
    ))
    elements.append(Spacer(1, 0.5 * cm))
    elements.append(Paragraph(
        "Construido con Claude Code (Anthropic)",
        styles["CoverMeta"]
    ))

    elements.append(PageBreak())
    return elements


def md_to_flowables(md_content, styles):
    """Convert markdown content to a list of reportlab flowables."""
    elements = []

    # Add cover page
    elements.extend(build_cover_page(styles))

    lines = md_content.split("\n")
    i = 0
    in_code_block = False
    code_lines = []
    section_counter = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Skip the top-level title and subtitle (already on cover page)
        if stripped.startswith("# ") and not stripped.startswith("## ") and i < 5:
            i += 1
            continue
        if stripped.startswith("## ") and i < 5:
            i += 1
            continue

        # Horizontal rule
        if stripped == "---":
            elements.append(Spacer(1, 4))
            elements.append(HRFlowable(
                width="100%", thickness=0.5, color=HexColor("#DDDDDD"),
                spaceAfter=4
            ))
            i += 1
            continue

        # Code blocks
        if stripped.startswith("```"):
            if in_code_block:
                # End code block
                code_text = "\n".join(code_lines)
                # Replace special chars for XML
                code_text = code_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                code_text = code_text.replace("\n", "<br/>")
                # Wrap in background
                elements.append(Spacer(1, 4))
                elements.append(Paragraph(code_text, styles["CodeBlock"]))
                elements.append(Spacer(1, 4))
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
                code_lines = []
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Section headers (### = section)
        if stripped.startswith("### "):
            title = stripped[4:].strip()
            # Remove numbering like "1. " at the start
            title_clean = re.sub(r'^\d+\.\s*', '', title)
            section_counter += 1
            elements.append(Spacer(1, 6))
            elements.append(Paragraph(
                f'<font color="{BLUE_MID}">{section_counter}.</font>  {clean_inline(title_clean)}',
                styles["SectionTitle"]
            ))
            elements.append(HRFlowable(
                width="100%", thickness=1.5, color=BLUE_MID,
                spaceAfter=8, spaceBefore=0
            ))
            i += 1
            continue

        # Subsection (####)
        if stripped.startswith("#### "):
            title = stripped[5:].strip()
            elements.append(Paragraph(clean_inline(title), styles["SubsectionTitle"]))
            i += 1
            continue

        # Table detection
        if "|" in stripped and stripped.startswith("|"):
            table_lines = []
            while i < len(lines) and "|" in lines[i].strip() and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            if len(table_lines) >= 3:
                header, data = parse_table(table_lines)
                if header and data:
                    elements.append(Spacer(1, 4))
                    elements.append(build_table_flowable(header, data, styles))
                    elements.append(Spacer(1, 8))
            continue

        # Blockquotes
        if stripped.startswith("> "):
            quote_text = stripped[2:]
            elements.append(Paragraph(
                f'\u201c{clean_inline(quote_text)}\u201d',
                styles["Quote"]
            ))
            i += 1
            continue

        # Bullet points
        if stripped.startswith("- "):
            bullet_text = stripped[2:]
            elements.append(Paragraph(
                f'\u2022  {clean_inline(bullet_text)}',
                styles["BulletItem"]
            ))
            i += 1
            continue

        # Numbered lists
        match_num = re.match(r'^(\d+)\.\s+(.+)', stripped)
        if match_num:
            num = match_num.group(1)
            text = match_num.group(2)
            elements.append(Paragraph(
                f'<font color="{BLUE_MID}"><b>{num}.</b></font>  {clean_inline(text)}',
                styles["BulletItem"]
            ))
            i += 1
            continue

        # Bold-only lines (like **Para los candidatos:**)
        if stripped.startswith("**") and stripped.endswith("**") and stripped.count("**") == 2:
            inner = stripped[2:-2]
            elements.append(Paragraph(clean_inline(f"<b>{inner}</b>"), styles["BoldBody"]))
            i += 1
            continue

        # Regular paragraph
        if stripped:
            elements.append(Paragraph(clean_inline(stripped), styles["BodyText2"]))
        else:
            elements.append(Spacer(1, 4))

        i += 1

    # Footer
    elements.append(Spacer(1, 20))
    elements.append(HRFlowable(
        width="100%", thickness=0.5, color=HexColor("#CCCCCC"),
        spaceAfter=8
    ))
    elements.append(Paragraph(
        "Construido con Claude Code (Anthropic) \u2014 Febrero 2026",
        styles["Footer"]
    ))

    return elements


# ── Page Number Footer ────────────────────────────────────────────────────────

def add_page_number(canvas, doc):
    """Add page number and subtle header/footer."""
    page_num = canvas.getPageNumber()
    if page_num == 1:
        return  # No footer on cover page

    canvas.saveState()
    # Page number
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(HexColor("#999999"))
    canvas.drawCentredString(A4[0] / 2, 1.2 * cm, f"{page_num}")

    # Top line accent
    canvas.setStrokeColor(BLUE_MID)
    canvas.setLineWidth(0.5)
    canvas.line(1.5 * cm, A4[1] - 1.2 * cm, A4[0] - 1.5 * cm, A4[1] - 1.2 * cm)

    canvas.restoreState()


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    base = Path(__file__).parent
    input_path = base / "System_Report_ES.md"
    output_path = base / "System_Report_ES.pdf"

    if not input_path.exists():
        print(f"Error: {input_path} not found")
        return

    content = input_path.read_text(encoding="utf-8")
    styles = get_styles()

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=1.5 * cm,
        rightMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.8 * cm,
        title="Sistema de Aplicaciones Laborales con IA",
        author="Carlos Eduardo Pomarino",
    )

    elements = md_to_flowables(content, styles)
    doc.build(elements, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Generated: {output_path}")


if __name__ == "__main__":
    main()
