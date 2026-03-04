"""
CV Generator — Converts cv.md to a styled .docx using Sally Torrance design spec.

Usage:
    python cv_generator.py <input_cv.md> <output_cv.docx>

Example:
    python cv_generator.py "Jobs/Adyen/cv.md" "Jobs/Adyen/cv.docx"
"""

import sys
import re
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ── Style Constants (Sally Torrance Design Spec) ─────────────────────────────

FONT_FAMILY = "Arial"

STYLE = {
    "name":           {"size": Pt(18), "color": RGBColor(0x00, 0x73, 0xCF), "bold": True},
    "contact":        {"size": Pt(10), "color": RGBColor(0x00, 0x00, 0x00), "bold": True},
    "tagline":        {"size": Pt(10), "color": RGBColor(0x00, 0x00, 0x00), "bold": False},
    "section_header": {"size": Pt(16), "color": RGBColor(0x05, 0x35, 0x61), "bold": True},
    "company":        {"size": Pt(12), "color": RGBColor(0x00, 0x73, 0xCF), "bold": True},
    "role":           {"size": Pt(10), "color": RGBColor(0x00, 0x00, 0x00), "bold": True},
    "bullet":         {"size": Pt(10), "color": RGBColor(0x00, 0x00, 0x00), "bold": False},
    "education":      {"size": Pt(10), "color": RGBColor(0x00, 0x73, 0xCF), "bold": True},
}


# ── Document Setup ────────────────────────────────────────────────────────────

def create_document():
    """Create a new document with tight margins and no default spacing."""
    doc = Document()

    # Set narrow margins
    for section in doc.sections:
        section.top_margin = Cm(1.0)
        section.bottom_margin = Cm(1.27)
        section.left_margin = Cm(0.8)
        section.right_margin = Cm(0.8)

    # Set default font
    style = doc.styles["Normal"]
    font = style.font
    font.name = FONT_FAMILY
    font.size = Pt(10)

    # Set default paragraph spacing to 0
    pf = style.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.15

    # Set up bullet list numbering definition
    numbering_part = doc.part.numbering_part
    numbering_xml = numbering_part._element

    # Add abstract numbering definition for bullet list
    abstractNum = OxmlElement("w:abstractNum")
    abstractNum.set(qn("w:abstractNumId"), "100")
    lvl = OxmlElement("w:lvl")
    lvl.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:start")
    start.set(qn("w:val"), "1")
    numFmt = OxmlElement("w:numFmt")
    numFmt.set(qn("w:val"), "bullet")
    lvlText = OxmlElement("w:lvlText")
    lvlText.set(qn("w:val"), "\uF0B7")
    lvlJc = OxmlElement("w:lvlJc")
    lvlJc.set(qn("w:val"), "left")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Symbol")
    rFonts.set(qn("w:hAnsi"), "Symbol")
    rFonts.set(qn("w:cs"), "Symbol")
    rFonts.set(qn("w:hint"), "default")
    rPr.append(rFonts)
    pPr_lvl = OxmlElement("w:pPr")
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), "360")
    ind.set(qn("w:hanging"), "360")
    pPr_lvl.append(ind)
    lvl.append(start)
    lvl.append(numFmt)
    lvl.append(lvlText)
    lvl.append(lvlJc)
    lvl.append(pPr_lvl)
    lvl.append(rPr)
    abstractNum.append(lvl)
    numbering_xml.append(abstractNum)

    # Add num element linking to abstract definition
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), "1")
    abstractNumId = OxmlElement("w:abstractNumId")
    abstractNumId.set(qn("w:val"), "100")
    num.append(abstractNumId)
    numbering_xml.append(num)

    return doc


def add_styled_paragraph(doc, text, style_key, alignment=None, space_before=None, space_after=None):
    """Add a paragraph with the given style."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    s = STYLE[style_key]
    run.font.name = FONT_FAMILY
    run.font.size = s["size"]
    run.font.color.rgb = s["color"]
    run.font.bold = s["bold"]

    # Set East Asian font fallback
    r_element = run._element
    rPr = r_element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = r_element.makeelement(qn("w:rFonts"), {})
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), FONT_FAMILY)
    rFonts.set(qn("w:hAnsi"), FONT_FAMILY)

    if alignment:
        p.alignment = alignment
    if space_before is not None:
        p.paragraph_format.space_before = space_before
    if space_after is not None:
        p.paragraph_format.space_after = space_after

    return p


def add_education_line(doc, text, space_after=None):
    """Add an education line with school name bold, degree/year not bold (both blue)."""
    p = doc.add_paragraph()
    edu_color = STYLE["education"]["color"]

    # Split on first " · " to separate school from degree
    parts = text.split(" · ", 1)
    school = parts[0] + " · " if len(parts) > 1 else parts[0]
    degree = parts[1] if len(parts) > 1 else ""

    # School name — bold, blue
    run1 = p.add_run(school)
    run1.font.name = FONT_FAMILY
    run1.font.size = STYLE["education"]["size"]
    run1.font.color.rgb = edu_color
    run1.font.bold = True

    # Degree + year — not bold, blue
    if degree:
        run2 = p.add_run(degree)
        run2.font.name = FONT_FAMILY
        run2.font.size = STYLE["education"]["size"]
        run2.font.color.rgb = edu_color
        run2.font.bold = False

    if space_after is not None:
        p.paragraph_format.space_after = space_after

    return p


def add_contact_line(doc, text, space_after=None):
    """Add the contact line with clickable hyperlinks for LinkedIn and website."""
    p = doc.add_paragraph()
    s = STYLE["contact"]

    # Known link domains — display text maps to full URL
    LINK_DOMAINS = {
        "linkedin.com": None,   # auto-prefix with https://
        "ce11.io": "https://www.ce11.io",
    }

    # Split contact text and separate link parts from plain parts
    parts = [part.strip() for part in text.split("·")]
    link_parts = []  # list of (display_text, url)
    plain_parts = []
    for part in parts:
        matched = False
        for domain, fixed_url in LINK_DOMAINS.items():
            if domain in part.lower():
                url = fixed_url if fixed_url else ("https://" + part if not part.startswith("http") else part)
                link_parts.append((part, url))
                matched = True
                break
        if not matched:
            plain_parts.append(part)

    # Add plain parts
    prefix_text = " · ".join(plain_parts)
    if link_parts:
        prefix_text += " · "

    run = p.add_run(prefix_text)
    run.font.name = FONT_FAMILY
    run.font.size = s["size"]
    run.font.color.rgb = s["color"]
    run.font.bold = s["bold"]

    # Add link parts as clickable hyperlinks
    for i, (display, url) in enumerate(link_parts):
        add_hyperlink(doc, p, display, url, s)
        if i < len(link_parts) - 1:
            sep_run = p.add_run(" · ")
            sep_run.font.name = FONT_FAMILY
            sep_run.font.size = s["size"]
            sep_run.font.color.rgb = s["color"]
            sep_run.font.bold = s["bold"]

    if space_after is not None:
        p.paragraph_format.space_after = space_after

    return p


def add_hyperlink(doc, paragraph, text, url, style):
    """Add a clickable hyperlink to a paragraph."""
    # Use the document part to create the relationship (not paragraph.part)
    r_id = doc.part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), FONT_FAMILY)
    rFonts.set(qn("w:hAnsi"), FONT_FAMILY)
    rPr.append(rFonts)

    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(style["size"].pt * 2)))
    rPr.append(sz)
    szCs = OxmlElement("w:szCs")
    szCs.set(qn("w:val"), str(int(style["size"].pt * 2)))
    rPr.append(szCs)

    color = OxmlElement("w:color")
    color.set(qn("w:val"), str(style["color"]))
    rPr.append(color)

    b = OxmlElement("w:b")
    b.set(qn("w:val"), "1" if style["bold"] else "0")
    rPr.append(b)

    # Underline to make it look like a link
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)

    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)

    paragraph._element.append(hyperlink)


def add_bullet(doc, text, space_after=None):
    """Add a bullet point using Word's native bullet list formatting."""
    p = doc.add_paragraph()
    s = STYLE["bullet"]

    # Add bullet text
    run = p.add_run(text)
    run.font.name = FONT_FAMILY
    run.font.size = s["size"]
    run.font.color.rgb = s["color"]
    run.font.bold = False

    # Apply Word native bullet list via numPr
    pPr = p._element.get_or_add_pPr()
    numPr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    numId = OxmlElement("w:numId")
    numId.set(qn("w:val"), "1")  # Will be set up in create_document
    numPr.append(ilvl)
    numPr.append(numId)
    pPr.append(numPr)

    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1) if space_after is None else space_after

    return p


# ── Markdown Parser ───────────────────────────────────────────────────────────

def parse_cv_md(content):
    """Parse cv.md content into structured sections."""
    lines = content.strip().split("\n")
    result = {
        "name": "",
        "contact": "",
        "tagline": "",
        "sections": [],  # list of {"type": "experience"|"education", "entries": [...]}
    }

    i = 0

    # Skip empty lines at start
    while i < len(lines) and not lines[i].strip():
        i += 1

    # Line 1: Name (bold markdown)
    if i < len(lines):
        result["name"] = strip_bold(lines[i].strip())
        i += 1

    # Line 2: Contact (bold markdown)
    if i < len(lines):
        result["contact"] = strip_bold(lines[i].strip())
        i += 1

    # Line 3: Tagline
    if i < len(lines):
        result["tagline"] = strip_bold(lines[i].strip())
        i += 1

    # Skip empty lines
    while i < len(lines) and not lines[i].strip():
        i += 1

    # Parse remaining sections
    current_section = None
    current_entry = None

    while i < len(lines):
        line = lines[i].strip()

        # Section header: **Experience** or **Education**
        if is_bold_line(line) and strip_bold(line).lower() in ("experience", "education", "certifications", "skills"):
            section_name = strip_bold(line)
            current_section = {"type": section_name.lower(), "entries": []}
            result["sections"].append(current_section)
            current_entry = None
            i += 1
            continue

        # Inside a section
        if current_section:
            if current_section["type"] == "education":
                # Education lines are single bold lines
                if is_bold_line(line) and line:
                    current_section["entries"].append({"text": strip_bold(line)})
                i += 1
                continue

            # Experience section
            if is_bold_line(line) and line:
                text = strip_bold(line)
                # Check if this is a company line or a role line
                # Company lines typically don't start with common role prefixes
                # and contain a city name. Role lines contain date patterns.
                has_date = bool(re.search(r'\b\d{4}\b', text)) or "Present" in text
                if has_date and current_entry and "company" in current_entry:
                    # This is a role line under the current company
                    current_entry["role"] = text
                else:
                    # This is a new company line
                    current_entry = {"company": text, "role": "", "bullets": []}
                    current_section["entries"].append(current_entry)
                i += 1
                continue

            # Bullet point
            if line.startswith("- ") and current_entry:
                bullet_text = line[2:].strip()
                current_entry["bullets"].append(bullet_text)
                i += 1
                continue

        i += 1

    return result


def is_bold_line(line):
    """Check if a line is wrapped in ** markers."""
    stripped = line.strip()
    return stripped.startswith("**") and stripped.endswith("**")


def strip_bold(text):
    """Remove ** bold markers from text."""
    text = text.strip()
    # Remove leading and trailing **
    while text.startswith("**"):
        text = text[2:]
    while text.endswith("**"):
        text = text[:-2]
    return text.strip()


# ── Document Builder ──────────────────────────────────────────────────────────

def build_docx(parsed, output_path):
    """Build the styled .docx from parsed CV data."""
    doc = create_document()

    # ── Name ──
    add_styled_paragraph(
        doc, parsed["name"], "name",
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=Pt(2)
    )

    # ── Contact Line ──
    add_contact_line(doc, parsed["contact"], space_after=Pt(2))

    # ── Tagline ──
    add_styled_paragraph(
        doc, parsed["tagline"], "tagline",
        space_after=Pt(8)
    )

    # ── Sections ──
    for section in parsed["sections"]:
        # Section header
        add_styled_paragraph(
            doc, section["type"].title(), "section_header",
            space_before=Pt(10),
            space_after=Pt(6)
        )

        if section["type"] == "education":
            for entry in section["entries"]:
                add_education_line(doc, entry["text"], space_after=Pt(2))
        else:
            # Experience entries
            for j, entry in enumerate(section["entries"]):
                # Company name
                space_b = Pt(8) if j > 0 else Pt(2)
                add_styled_paragraph(
                    doc, entry.get("company", ""), "company",
                    space_before=space_b,
                    space_after=Pt(1)
                )

                # Role + period
                if entry.get("role"):
                    add_styled_paragraph(
                        doc, entry["role"], "role",
                        space_after=Pt(2)
                    )

                # Bullets
                for k, bullet_text in enumerate(entry.get("bullets", [])):
                    is_last = k == len(entry["bullets"]) - 1
                    add_bullet(doc, bullet_text, space_after=Pt(3) if is_last else None)

    # Save
    doc.save(str(output_path))
    return output_path


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 3:
        print("Usage: python cv_generator.py <input_cv.md> <output_cv.docx>")
        print('Example: python cv_generator.py "Jobs/Adyen/cv.md" "Jobs/Adyen/cv.docx"')
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)

    # Create output directory if needed
    output_path.parent.mkdir(parents=True, exist_ok=True)

    content = input_path.read_text(encoding="utf-8")
    parsed = parse_cv_md(content)

    if not parsed["name"]:
        print("Error: Could not parse CV name from the input file.")
        print("Expected format: First line should be **Name** in bold markdown.")
        sys.exit(1)

    build_docx(parsed, output_path)
    print(f"Generated: {output_path}")


if __name__ == "__main__":
    main()
