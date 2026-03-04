"""
Cover Letter Generator — Converts cover_letter.md to a styled .docx.

Usage:
    python cover_letter_generator.py <input_cover_letter.md> <output_cover_letter.docx>

Example:
    python cover_letter_generator.py "Jobs/kaiko/cover_letter.md" "Jobs/kaiko/cover_letter.docx"
"""

import sys
import re
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

FONT_FAMILY = "Times New Roman"
BLUE = RGBColor(0x00, 0x73, 0xCF)
BLACK = RGBColor(0x00, 0x00, 0x00)


def create_document():
    """Create a new document with standard letter margins."""
    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(1.27)
        section.bottom_margin = Cm(1.27)
        section.left_margin = Cm(1.27)
        section.right_margin = Cm(1.27)

    style = doc.styles["Normal"]
    font = style.font
    font.name = FONT_FAMILY
    font.size = Pt(11)
    pf = style.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.15
    return doc


def add_paragraph(doc, text, bold=False, color=BLACK, size=Pt(11), space_after=Pt(0), space_before=Pt(0), alignment=None):
    """Add a styled paragraph."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = FONT_FAMILY
    run.font.size = size
    run.font.color.rgb = color
    run.font.bold = bold
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = r.makeelement(qn("w:rFonts"), {})
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), FONT_FAMILY)
    rFonts.set(qn("w:hAnsi"), FONT_FAMILY)
    p.paragraph_format.space_after = space_after
    p.paragraph_format.space_before = space_before
    p.alignment = alignment if alignment else WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def parse_cover_letter(content):
    """Parse cover letter markdown into structured parts."""
    lines = content.strip().split("\n")
    parts = {
        "header_lines": [],
        "salutation": "",
        "body_paragraphs": [],
        "closing": "",
        "signature_lines": [],
    }

    i = 0
    # Parse header lines (date, company, subject) until "Dear..."
    while i < len(lines):
        line = lines[i].strip()
        if line.lower().startswith("dear "):
            parts["salutation"] = line
            i += 1
            break
        if line:
            parts["header_lines"].append(line)
        i += 1

    # Parse body paragraphs (separated by blank lines) until "Yours sincerely"
    current_para = []
    while i < len(lines):
        line = lines[i].strip()
        if line.lower().startswith("yours sincerely") or line.lower().startswith("yours faithfully"):
            parts["closing"] = line
            i += 1
            break
        if line == "":
            if current_para:
                parts["body_paragraphs"].append(" ".join(current_para))
                current_para = []
        else:
            current_para.append(line)
        i += 1

    if current_para:
        parts["body_paragraphs"].append(" ".join(current_para))

    # Parse signature lines (name, phone, email)
    while i < len(lines):
        line = lines[i].strip()
        if line:
            parts["signature_lines"].append(line)
        i += 1

    return parts


def build_docx(parts, output_path):
    """Build the styled .docx from parsed cover letter."""
    doc = create_document()

    # Header lines (date, company, subject)
    for j, line in enumerate(parts["header_lines"]):
        is_subject = line.lower().startswith("subject:")
        add_paragraph(
            doc, line,
            bold=is_subject,
            color=BLACK,
            size=Pt(11),
            space_after=Pt(2),
        )

    # Blank line between header and salutation
    add_paragraph(doc, "", space_before=Pt(0), space_after=Pt(0))

    # Salutation
    add_paragraph(doc, parts["salutation"], bold=False, space_before=Pt(0), space_after=Pt(8))

    # Body paragraphs
    for j, para in enumerate(parts["body_paragraphs"]):
        space_b = Pt(8) if j > 0 else Pt(0)
        add_paragraph(doc, para, space_before=space_b, space_after=Pt(0))

    # Blank lines before closing
    add_paragraph(doc, "", space_before=Pt(0), space_after=Pt(0))

    # Closing
    add_paragraph(doc, parts["closing"], space_before=Pt(0), space_after=Pt(0))

    # Signature lines
    for j, line in enumerate(parts["signature_lines"]):
        is_name = j == 0
        add_paragraph(
            doc, line,
            bold=is_name,
            color=BLUE if is_name else BLACK,
            size=Pt(11),
            space_before=Pt(4) if j == 0 else Pt(0),
            space_after=Pt(0),
        )

    doc.save(str(output_path))
    return output_path


def main():
    if len(sys.argv) < 3:
        print("Usage: python cover_letter_generator.py <input.md> <output.docx>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    content = input_path.read_text(encoding="utf-8")
    parts = parse_cover_letter(content)

    if not parts["body_paragraphs"]:
        print("Error: Could not parse body paragraphs from cover letter.")
        sys.exit(1)

    build_docx(parts, output_path)
    print(f"Generated: {output_path}")


if __name__ == "__main__":
    main()
