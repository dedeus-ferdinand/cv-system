"""
Workflow Diagram Generator — 2-page presentation of the AI Application System.

Page 1: System workflow diagram (how the pipeline works)
Page 2: Hyper-personalization table (what an HR expert can customize)

Usage:
    python workflow_diagram.py

Generates: Workflow_Diagram.pdf
"""
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from pathlib import Path


# ── Colors ───────────────────────────────────────────────────────────────────

YOU_CLR = HexColor("#43A047")     # Green — human input
AI_CLR = HexColor("#1E88E5")      # Blue — AI processing
OUT_CLR = HexColor("#607D8B")     # Gray — deliverable
GATE_CLR = HexColor("#F4511E")    # Orange — human gate
HR_CLR = HexColor("#7B1FA2")      # Purple — HR expert highlight

DARK = HexColor("#0D2137")
MID_BLUE = HexColor("#0073CF")
TEXT_MAIN = HexColor("#333333")
TEXT_SEC = HexColor("#555555")
TEXT_LIGHT = HexColor("#999999")
ARROW_CLR = HexColor("#B0BEC5")
CARD_BORDER = HexColor("#D5DAE0")
FOUND_BG = HexColor("#F0F4F8")
FOUND_BORDER = HexColor("#CBD5E1")
SIDEBAR_BG = HexColor("#FFF8F0")
SIDEBAR_BORDER = HexColor("#FFCCBC")
OPT_HEADER = HexColor("#455A64")

P2_ROW_ALT = HexColor("#F0F5FA")  # Light blue for alternating table rows

W, H = landscape(A4)  # 842 x 595
ML, MR = 30, 30
UW = W - ML - MR


# ── Drawing Helpers ──────────────────────────────────────────────────────────

def rbox(c, x, y, w, h, r=5, fill=white, stroke=None, lw=0.8):
    c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
        c.roundRect(x, y, w, h, r, fill=1, stroke=1)
    else:
        c.roundRect(x, y, w, h, r, fill=1, stroke=0)


def draw_tag(c, label, x, y, color):
    """Draw a colored tag badge. Returns x position after tag for text."""
    widths = {"T\u00da": 23, "IA": 20, "\u2192": 17, "\u2713": 17}
    tw = widths.get(label, 23)
    th = 13
    ry = y - 3
    c.setFillColor(color)
    c.roundRect(x, ry, tw, th, 3.5, fill=1, stroke=0)
    fs = 6.5
    c.setFont("Helvetica-Bold", fs)
    c.setFillColor(white)
    sw = c.stringWidth(label, "Helvetica-Bold", fs)
    tx = x + (tw - sw) / 2
    ty = ry + (th - fs) / 2 + 0.5
    c.drawString(tx, ty, label)
    return x + tw + 5


def tline(c, tag, color, text, x, y, sz=7.5):
    """Tagged line: [TAG] text."""
    tx = draw_tag(c, tag, x, y, color)
    c.setFont("Helvetica", sz)
    c.setFillColor(TEXT_MAIN)
    c.drawString(tx, y + 1, text)


def small_arrow(c, x, y1, y2):
    c.setStrokeColor(ARROW_CLR)
    c.setFillColor(ARROW_CLR)
    c.setLineWidth(1.2)
    c.line(x, y1, x, y2 + 4)
    p = c.beginPath()
    p.moveTo(x, y2)
    p.lineTo(x - 3, y2 + 5)
    p.lineTo(x + 3, y2 + 5)
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def big_arrow(c, x1, y, x2):
    c.setStrokeColor(ARROW_CLR)
    c.setFillColor(ARROW_CLR)
    c.setLineWidth(2.2)
    c.line(x1, y, x2 - 7, y)
    p = c.beginPath()
    p.moveTo(x2, y)
    p.lineTo(x2 - 9, y + 5)
    p.lineTo(x2 - 9, y - 5)
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def horiz_arrow(c, cx, cy):
    """Small horizontal arrow for foundation flow."""
    c.setStrokeColor(ARROW_CLR)
    c.setFillColor(ARROW_CLR)
    c.setLineWidth(1.5)
    c.line(cx, cy, cx + 14, cy)
    p = c.beginPath()
    p.moveTo(cx + 16, cy)
    p.lineTo(cx + 12, cy + 3)
    p.lineTo(cx + 12, cy - 3)
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def dashed(c, x1, y, x2, color=HexColor("#CCCCCC")):
    c.setStrokeColor(color)
    c.setLineWidth(0.6)
    c.setDash(3, 3)
    c.line(x1, y, x2, y)
    c.setDash()


# ── Card Renderers ───────────────────────────────────────────────────────────

LINE_H = 15       # height per tagged line
ARROW_H = 13      # height per arrow


def draw_card(c, x, bot, w, h, title, lines, header_color=DARK, header_h=24):
    """
    Generic card renderer.
    lines: list of ("tag", label, color, text) or ("arrow",)
    Content is vertically centered within available space.
    """
    top = bot + h
    pad = 10

    rbox(c, x, bot, w, h, 6, white, CARD_BORDER)

    c.setFillColor(header_color)
    c.roundRect(x, top - header_h, w, header_h, 6, fill=1, stroke=0)
    c.rect(x, top - header_h, w, 8, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(white)
    sw = c.stringWidth(title, "Helvetica-Bold", 10)
    c.drawString(x + (w - sw) / 2, top - 16, title)

    content_h = 0
    for item in lines:
        content_h += LINE_H if item[0] == "tag" else ARROW_H

    avail = h - header_h - 10
    offset = (avail - content_h) / 2
    cy = top - header_h - 8 - offset

    mx = x + w / 2

    for item in lines:
        if item[0] == "tag":
            tline(c, item[1], item[2], item[3], x + pad, cy)
            cy -= LINE_H
        elif item[0] == "arrow":
            small_arrow(c, mx, cy + 5, cy - 5)
            cy -= ARROW_H


def draw_opt_card(c, x, bot, w, h, title, lines):
    """Optional branch card with smaller font and 'Opcional' badge."""
    top = bot + h
    pad = 9
    hh = 20

    rbox(c, x, bot, w, h, 5, white, CARD_BORDER, 0.6)

    c.setFillColor(OPT_HEADER)
    c.roundRect(x, top - hh, w, hh, 5, fill=1, stroke=0)
    c.rect(x, top - hh, w, 7, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(white)
    sw = c.stringWidth(title, "Helvetica-Bold", 8.5)
    c.drawString(x + (w - sw) / 2, top - 14, title)

    bw, bh = 44, 12
    bx = x + w - bw - 4
    by = top - 3
    c.setFillColor(HexColor("#FFF9C4"))
    c.setStrokeColor(HexColor("#FBC02D"))
    c.setLineWidth(0.5)
    c.roundRect(bx, by, bw, bh, 3, fill=1, stroke=1)
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(HexColor("#E65100"))
    bsw = c.stringWidth("Opcional", "Helvetica-Bold", 6)
    c.drawString(bx + (bw - bsw) / 2, by + 3, "Opcional")

    ol, oa = 13, 11
    content_h = sum(ol if i[0] == "tag" else oa for i in lines)
    avail = h - hh - 8
    offset = (avail - content_h) / 2
    cy = top - hh - 6 - offset
    mx = x + w / 2

    for item in lines:
        if item[0] == "tag":
            tline(c, item[1], item[2], item[3], x + pad, cy, 7)
            cy -= ol
        elif item[0] == "arrow":
            small_arrow(c, mx, cy + 3, cy - 4)
            cy -= oa


# ── Page 1: Workflow Diagram ─────────────────────────────────────────────────

def draw_page1(c):

    # ════════════════════════════════════════════════════════════════════════
    # TITLE BLOCK
    # ════════════════════════════════════════════════════════════════════════

    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(DARK)
    c.drawString(ML, 556, "Sistema de Aplicaciones Laborales con IA")

    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(MID_BLUE)
    c.drawString(ML, 539, "Una Carrera. Infinitas Aplicaciones Personalizadas.")

    c.setFont("Helvetica", 8.5)
    c.setFillColor(TEXT_SEC)
    c.drawString(ML, 526,
                 "La IA hace el trabajo pesado. "
                 "Tu experiencia moldea cada resultado.")

    c.setFont("Helvetica", 6.5)
    c.setFillColor(TEXT_LIGHT)
    c.drawRightString(W - MR, 553, "Febrero 2026")

    c.setStrokeColor(MID_BLUE)
    c.setLineWidth(2)
    c.line(ML, 518, W - MR, 518)

    # ════════════════════════════════════════════════════════════════════════
    # LEGEND
    # ════════════════════════════════════════════════════════════════════════

    ly = 503
    legend = [
        ("T\u00da", YOU_CLR, "Tu Input"),
        ("IA", AI_CLR, "Procesamiento IA"),
        ("\u2192", OUT_CLR, "Entregable"),
        ("\u2713", GATE_CLR, "Tu Decisi\u00f3n"),
    ]
    lx = ML + 8
    for tag, color, label in legend:
        tx = draw_tag(c, tag, lx, ly, color)
        c.setFont("Helvetica", 7.5)
        c.setFillColor(TEXT_MAIN)
        c.drawString(tx, ly + 1, label)
        lx += 160

    # ════════════════════════════════════════════════════════════════════════
    # FOUNDATION — BIBLIOTECA MAESTRA (clearly labeled as first step)
    # ════════════════════════════════════════════════════════════════════════

    ft, fb = 490, 408   # 82pt tall
    rbox(c, ML, fb, UW, ft - fb, 5, FOUND_BG, FOUND_BORDER, 0.6)

    # Title — prominent, clearly "first step"
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(DARK)
    c.drawString(ML + 12, ft - 14,
                 "PRIMER PASO \u2014 CREAR LA BIBLIOTECA MAESTRA")

    # Subtitle
    c.setFont("Helvetica", 7.5)
    c.setFillColor(TEXT_SEC)
    title_w = c.stringWidth(
        "PRIMER PASO \u2014 CREAR LA BIBLIOTECA MAESTRA",
        "Helvetica-Bold", 10)
    c.drawString(ML + 12 + title_w + 12, ft - 14,
                 "(una vez por candidato)")

    # Row 1: Inputs — CVs + interview
    fy1 = 449
    sec_w = (UW - 50) / 2
    s1_x = ML + 12
    a1_x = s1_x + sec_w - 10
    s2_x = a1_x + 22

    tline(c, "T\u00da", YOU_CLR,
          "CVs, documentos y m\u00e9tricas de toda tu carrera",
          s1_x, fy1, 7)
    horiz_arrow(c, a1_x, fy1 + 3)
    tline(c, "T\u00da", YOU_CLR,
          "Entrevista profunda \u2014 compartes historias "
          "para descubrir logros",
          s2_x, fy1, 7)

    # Row 2: Processing → Output
    fy2 = 431
    tline(c, "IA", AI_CLR,
          "Extrae y estructura en la Biblioteca Maestra de Logros",
          s1_x, fy2, 7)
    horiz_arrow(c, a1_x, fy2 + 3)
    tline(c, "\u2192", OUT_CLR,
          "Fuente de verdad reutilizable para cada aplicaci\u00f3n",
          s2_x, fy2, 7)

    # HR expert note (purple callout)
    note_y = 414
    c.setFillColor(HR_CLR)
    c.circle(ML + 16, note_y + 3, 2.5, fill=1, stroke=0)
    c.setFont("Helvetica-BoldOblique", 6.5)
    c.setFillColor(HR_CLR)
    c.drawString(ML + 23, note_y,
                 "Un experto en RRHH guiando la entrevista "
                 "descubrir\u00eda logros que el candidato no ve")

    # ════════════════════════════════════════════════════════════════════════
    # PIPELINE LABEL
    # ════════════════════════════════════════════════════════════════════════

    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(DARK)
    c.drawString(ML, 396, "PIPELINE POR APLICACI\u00d3N")
    c.setFont("Helvetica", 7)
    c.setFillColor(TEXT_SEC)
    pw = c.stringWidth("PIPELINE POR APLICACI\u00d3N", "Helvetica-Bold", 8.5)
    c.drawString(ML + pw + 8, 396,
                 "(se repite para cada postulaci\u00f3n)")
    dashed(c, ML, 392, W - MR)

    # ════════════════════════════════════════════════════════════════════════
    # THREE STEP CARDS
    # ════════════════════════════════════════════════════════════════════════

    card_w = 220
    card_h = 185
    gap = 34
    total = 3 * card_w + 2 * gap
    sx = ML + (UW - total) / 2
    ct = 389
    cb = ct - card_h   # 204

    # Step 1: ANALIZAR
    x1 = sx
    draw_card(c, x1, cb, card_w, card_h, "\u2460  ANALIZAR", [
        ("tag", "T\u00da", YOU_CLR, "Pega la descripci\u00f3n del puesto"),
        ("arrow",),
        ("tag", "IA", AI_CLR, "Construye perfil de candidato ideal"),
        ("tag", "IA", AI_CLR, "Extrae palabras clave ATS"),
        ("tag", "IA", AI_CLR, "Mapea todos los requisitos"),
        ("tag", "IA", AI_CLR, "Analiza brechas vs. CV Maestro"),
        ("arrow",),
        ("tag", "\u2192", OUT_CLR, "An\u00e1lisis profundo del puesto"),
        ("arrow",),
        ("tag", "\u2713", GATE_CLR, "Validas y agregas contexto"),
    ])

    # Arrow 1→2
    big_arrow(c, x1 + card_w, cb + card_h / 2, x1 + card_w + gap)

    # Step 2: REDACTAR
    x2 = x1 + card_w + gap
    draw_card(c, x2, cb, card_w, card_h, "\u2461  REDACTAR", [
        ("tag", "IA", AI_CLR, "Escribe bullets personalizados por rol"),
        ("tag", "IA", AI_CLR, "Optimiza para sistemas ATS"),
        ("tag", "IA", AI_CLR, "Reformula brechas como fortalezas"),
        ("arrow",),
        ("tag", "\u2192", OUT_CLR, "Set de bullets personalizado"),
        ("arrow",),
        ("tag", "\u2713", GATE_CLR, "Ajustas tono, \u00e9nfasis y redacci\u00f3n"),
    ])

    # Arrow 2→3
    big_arrow(c, x2 + card_w, cb + card_h / 2, x2 + card_w + gap)

    # Step 3: ENSAMBLAR
    x3 = x2 + card_w + gap
    draw_card(c, x3, cb, card_w, card_h, "\u2462  ENSAMBLAR", [
        ("tag", "IA", AI_CLR, "Ejecuta 4 controles de calidad"),
        ("tag", "IA", AI_CLR, "Ensambla el CV final"),
        ("tag", "IA", AI_CLR, "Genera documento con dise\u00f1o"),
        ("arrow",),
        ("tag", "\u2192", OUT_CLR, "CV listo para enviar (.docx)"),
        ("arrow",),
        ("tag", "\u2713", GATE_CLR, "Revisi\u00f3n y aprobaci\u00f3n final"),
    ])

    # ════════════════════════════════════════════════════════════════════════
    # OPTIONAL CARDS + BRANCH LINES
    # ════════════════════════════════════════════════════════════════════════

    opt_w = 205
    opt_h = 130
    opt_bot = 50
    opt_top = opt_bot + opt_h   # 180

    o1_x = ML + 18
    o2_x = o1_x + opt_w + 25
    o1_mid = o1_x + opt_w / 2
    o2_mid = o2_x + opt_w / 2
    s2_mid = x2 + card_w / 2

    # 1) Branch lines FIRST (behind cards)
    branch_split_y = 190

    c.setStrokeColor(ARROW_CLR)
    c.setLineWidth(1.3)
    c.setDash(4, 3)
    c.line(s2_mid, cb, s2_mid, branch_split_y)
    c.line(o1_mid, branch_split_y, o2_mid, branch_split_y)
    c.line(o1_mid, branch_split_y, o1_mid, opt_top + 3)
    c.line(o2_mid, branch_split_y, o2_mid, opt_top + 3)
    c.setDash()

    for ax in [o1_mid, o2_mid]:
        c.setFillColor(ARROW_CLR)
        p = c.beginPath()
        p.moveTo(ax, opt_top + 3)
        p.lineTo(ax - 3, opt_top + 9)
        p.lineTo(ax + 3, opt_top + 9)
        p.close()
        c.drawPath(p, fill=1, stroke=0)

    # 2) Label ON TOP of lines
    label_text = "RAMAS OPCIONALES  (despu\u00e9s del Paso 2)"
    c.setFont("Helvetica-Bold", 8)
    label_w = c.stringWidth(label_text, "Helvetica-Bold", 8)
    rbox(c, ML - 2, 193, label_w + 14, 14, 0, white)
    c.setFillColor(MID_BLUE)
    c.drawString(ML, 198, label_text)
    dashed(c, ML + label_w + 15, 194, W - MR)

    # 3) Optional cards
    draw_opt_card(c, o1_x, opt_bot, opt_w, opt_h,
                  "CARTA DE PRESENTACI\u00d3N", [
        ("tag", "T\u00da", YOU_CLR, "Comparte tu motivaci\u00f3n personal"),
        ("arrow",),
        ("tag", "IA", AI_CLR, "Carta estructurada de 4 p\u00e1rrafos"),
        ("tag", "IA", AI_CLR, "Verificada, 450 palabras m\u00e1x"),
        ("arrow",),
        ("tag", "\u2192", OUT_CLR, "Carta de presentaci\u00f3n (.docx)"),
        ("tag", "\u2713", GATE_CLR, "Refinas y apruebas"),
    ])

    draw_opt_card(c, o2_x, opt_bot, opt_w, opt_h,
                  "OPTIMIZACI\u00d3N ATS", [
        ("tag", "T\u00da", YOU_CLR, "Pega palabras clave faltantes"),
        ("arrow",),
        ("tag", "IA", AI_CLR, "Integra sin afectar calidad"),
        ("tag", "IA", AI_CLR, "Muestra diferencias antes/despu\u00e9s"),
        ("arrow",),
        ("tag", "\u2192", OUT_CLR, "CV actualizado (.docx)"),
        ("tag", "\u2713", GATE_CLR, "Refinas y apruebas"),
    ])

    # ════════════════════════════════════════════════════════════════════════
    # QUALITY SIDEBAR (compact spacing)
    # ════════════════════════════════════════════════════════════════════════

    sb_x = o2_x + opt_w + 25
    sb_w = W - MR - sb_x
    sb_bot = opt_bot
    sb_h = opt_h

    rbox(c, sb_x, sb_bot, sb_w, sb_h, 5, SIDEBAR_BG, SIDEBAR_BORDER, 0.8)

    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(GATE_CLR)
    c.drawString(sb_x + 12, sb_bot + sb_h - 20, "TU EXPERIENCIA")
    c.drawString(sb_x + 12, sb_bot + sb_h - 32, "IMPULSA LA CALIDAD")

    c.setStrokeColor(HexColor("#FFCCBC"))
    c.setLineWidth(0.5)
    c.line(sb_x + 12, sb_bot + sb_h - 38,
           sb_x + sb_w - 12, sb_bot + sb_h - 38)

    items = [
        ("T\u00fa decides qu\u00e9 se queda, qu\u00e9", True),
        ("cambia y qu\u00e9 se elimina", False),
        ("", False),
        ("Nada se env\u00eda sin tu aprobaci\u00f3n", True),
        ("\u2014 la IA propone, t\u00fa decides", False),
        ("", False),
        ("Cada logro es trazable a", True),
        ("experiencia real \u2014 sin", False),
        ("fabricaci\u00f3n, nunca", False),
    ]
    sy = sb_bot + sb_h - 48
    for text, bold in items:
        if not text:
            sy -= 4
            continue
        c.setFont("Helvetica-Bold" if bold else "Helvetica", 7)
        c.setFillColor(TEXT_MAIN)
        c.drawString(sb_x + 12, sy, text)
        sy -= 10

    # ════════════════════════════════════════════════════════════════════════
    # DASHBOARD FOOTER
    # ════════════════════════════════════════════════════════════════════════

    dy, dh = 22, 22
    rbox(c, ML, dy, UW, dh, 4, DARK)

    txt = ("PANEL  \u2014  Seguimiento de todas tus aplicaciones: "
           "estado, entregables, pr\u00f3ximos pasos")
    c.setFont("Helvetica-Bold", 7.5)
    c.setFillColor(white)
    sw = c.stringWidth(txt, "Helvetica-Bold", 7.5)
    c.drawString(ML + (UW - sw) / 2, dy + 7, txt)


# ── Page 2: Hyper-Personalization ────────────────────────────────────────────

def draw_page2(c):

    # ════════════════════════════════════════════════════════════════════════
    # TITLE BLOCK
    # ════════════════════════════════════════════════════════════════════════

    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(DARK)
    c.drawString(ML, 556, "Hiper-Personalizaci\u00f3n del Sistema")

    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(HR_CLR)
    c.drawString(ML, 539, "Tu metodolog\u00eda. Tu sistema. Multiplicado.")

    c.setFont("Helvetica", 8.5)
    c.setFillColor(TEXT_SEC)
    c.drawString(ML, 524,
                 "Podemos capturar tu proceso exacto de crear CVs y cartas "
                 "\u2014 tal como lo haces hoy \u2014 y automatizarlo.")
    c.drawString(ML, 511,
                 "T\u00fa defines cada regla y cada criterio. "
                 "La IA los ejecuta a escala.")

    c.setFont("Helvetica", 6.5)
    c.setFillColor(TEXT_LIGHT)
    c.drawRightString(W - MR, 553, "Febrero 2026")

    c.setStrokeColor(HR_CLR)
    c.setLineWidth(2)
    c.line(ML, 503, W - MR, 503)

    # ════════════════════════════════════════════════════════════════════════
    # PERSONALIZATION TABLE
    # ════════════════════════════════════════════════════════════════════════

    table_x = ML
    table_w = UW
    col1_w = 210
    row_h = 33
    header_h = 28

    rows = [
        ("Proceso de descubrimiento",
         "Tus preguntas y t\u00e9cnicas para extraer historias "
         "y descubrir logros que el candidato no ve"),
        ("Principios de redacci\u00f3n",
         "Tus reglas de qu\u00e9 hace un bullet efectivo "
         "\u2014 tu criterio de calidad, no uno gen\u00e9rico"),
        ("Formato de logros",
         "Tu f\u00f3rmula para presentar cada logro "
         "(ej. Acci\u00f3n \u2192 Entregable \u2192 Impacto cuantificado)"),
        ("Controles de calidad",
         "Tus est\u00e1ndares convertidos en checks autom\u00e1ticos "
         "que corren antes de entregar"),
        ("Carta de presentaci\u00f3n",
         "Tu estructura de cover letter: p\u00e1rrafos, "
         "contenido por secci\u00f3n, tono"),
        ("Estilo de escritura",
         "Directo, formal, conversacional "
         "\u2014 el tono que t\u00fa recomiendas a tus candidatos"),
        ("Estrategia ATS",
         "Tu m\u00e9todo para integrar palabras clave "
         "sin perder calidad de redacci\u00f3n"),
        ("Flujo de trabajo completo",
         "Tu proceso de principio a fin \u2014 exactamente "
         "como lo haces hoy, pero automatizado"),
    ]

    n_rows = len(rows)
    table_top = 490

    # Header row
    hy = table_top - header_h
    c.setFillColor(DARK)
    c.roundRect(table_x, hy, table_w, header_h, 5, fill=1, stroke=0)
    c.rect(table_x, hy, table_w, 8, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(white)
    c.drawString(table_x + 15, hy + 10,
                 "QU\u00c9 SE PERSONALIZA")
    c.drawString(table_x + col1_w + 15, hy + 10,
                 "TU EXPERTISE SE CONVIERTE EN...")

    # Column separator
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.5)
    c.line(table_x + col1_w, table_top - header_h,
           table_x + col1_w, table_top - header_h - n_rows * row_h)

    # Data rows
    for i, (title, desc) in enumerate(rows):
        ry = table_top - header_h - (i + 1) * row_h

        bg = P2_ROW_ALT if i % 2 == 0 else white

        if i == n_rows - 1:
            c.setFillColor(bg)
            c.roundRect(table_x, ry, table_w, row_h, 5,
                        fill=1, stroke=0)
            c.rect(table_x, ry + 5, table_w, row_h - 5,
                   fill=1, stroke=0)
        else:
            rbox(c, table_x, ry, table_w, row_h, 0, bg)

        c.setStrokeColor(CARD_BORDER)
        c.setLineWidth(0.3)
        c.line(table_x, ry + row_h,
               table_x + table_w, ry + row_h)

        c.setFont("Helvetica-Bold", 8.5)
        c.setFillColor(DARK)
        c.drawString(table_x + 15, ry + row_h / 2 - 2, title)

        c.setFont("Helvetica", 7.5)
        c.setFillColor(TEXT_SEC)
        c.drawString(table_x + col1_w + 15, ry + row_h / 2 - 2, desc)

    # Table outer border
    table_bot = table_top - header_h - n_rows * row_h
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.8)
    c.roundRect(table_x, table_bot, table_w,
                header_h + n_rows * row_h, 5, fill=0, stroke=1)

    # ════════════════════════════════════════════════════════════════════════
    # SCALABILITY VISUAL
    # ════════════════════════════════════════════════════════════════════════

    vis_top = table_bot - 25

    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(DARK)
    c.drawString(ML, vis_top, "ESCALABILIDAD")
    dashed(c, ML + 90, vis_top + 4, W - MR)

    # Three-column: Expert → System → Candidates
    box_w = 180
    box_h = 55
    box_gap = 60
    total_vis = 3 * box_w + 2 * box_gap
    vis_sx = ML + (UW - total_vis) / 2
    vis_by = vis_top - 70

    # Box 1: TU METODOLOGIA (purple)
    b1_x = vis_sx
    rbox(c, b1_x, vis_by, box_w, box_h, 6,
         HexColor("#F3E5F5"), HR_CLR, 1.2)
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(HR_CLR)
    t1 = "TU METODOLOG\u00cdA"
    sw1 = c.stringWidth(t1, "Helvetica-Bold", 10)
    c.drawString(b1_x + (box_w - sw1) / 2,
                 vis_by + box_h / 2 + 5, t1)
    c.setFont("Helvetica", 7)
    c.setFillColor(TEXT_SEC)
    sub1 = "Preguntas, principios, est\u00e1ndares, flujo"
    ssw1 = c.stringWidth(sub1, "Helvetica", 7)
    c.drawString(b1_x + (box_w - ssw1) / 2,
                 vis_by + box_h / 2 - 10, sub1)

    # Arrow 1 → 2
    big_arrow(c, b1_x + box_w + 5, vis_by + box_h / 2,
              b1_x + box_w + box_gap - 5)

    # Box 2: SISTEMA AUTOMATIZADO (blue)
    b2_x = b1_x + box_w + box_gap
    rbox(c, b2_x, vis_by, box_w, box_h, 6,
         HexColor("#E3F2FD"), MID_BLUE, 1.2)
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(MID_BLUE)
    t2 = "SISTEMA AUTOMATIZADO"
    sw2 = c.stringWidth(t2, "Helvetica-Bold", 9)
    c.drawString(b2_x + (box_w - sw2) / 2,
                 vis_by + box_h / 2 + 5, t2)
    c.setFont("Helvetica", 7)
    c.setFillColor(TEXT_SEC)
    sub2 = "Tu proceso, ejecutado por IA"
    ssw2 = c.stringWidth(sub2, "Helvetica", 7)
    c.drawString(b2_x + (box_w - ssw2) / 2,
                 vis_by + box_h / 2 - 10, sub2)

    # Arrow 2 → 3
    big_arrow(c, b2_x + box_w + 5, vis_by + box_h / 2,
              b2_x + box_w + box_gap - 5)

    # Box 3: TUS CANDIDATOS (green)
    b3_x = b2_x + box_w + box_gap
    rbox(c, b3_x, vis_by, box_w, box_h, 6,
         HexColor("#E8F5E9"), YOU_CLR, 1.2)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(YOU_CLR)
    clients = ["Candidato 1", "Candidato 2", "Candidato 3", "..."]
    cy = vis_by + box_h - 12
    for cl in clients:
        csw = c.stringWidth(cl, "Helvetica-Bold", 8)
        c.drawString(b3_x + (box_w - csw) / 2, cy, cl)
        cy -= 12

    # Scale message
    msg_y = vis_by - 20
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(DARK)
    msg = ("Tu forma de trabajar \u2014 exactamente como la "
           "haces hoy \u2014 automatizada y escalada.")
    msw = c.stringWidth(msg, "Helvetica-Bold", 8.5)
    c.drawString(ML + (UW - msw) / 2, msg_y, msg)

    # ════════════════════════════════════════════════════════════════════════
    # FOOTER
    # ════════════════════════════════════════════════════════════════════════

    dy, dh = 22, 22
    rbox(c, ML, dy, UW, dh, 4, DARK)

    txt = ("Cada candidato que pasa por tu sistema recibe "
           "tu metodolog\u00eda completa \u2014 "
           "no una plantilla gen\u00e9rica")
    c.setFont("Helvetica-Bold", 7.5)
    c.setFillColor(white)
    sw = c.stringWidth(txt, "Helvetica-Bold", 7.5)
    c.drawString(ML + (UW - sw) / 2, dy + 7, txt)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    out_path = Path(__file__).parent / "Workflow_Diagram.pdf"
    c = canvas.Canvas(str(out_path), pagesize=landscape(A4))
    c.setTitle("Sistema de Aplicaciones Laborales con IA")
    c.setAuthor("Carlos Eduardo Pomarino")

    draw_page1(c)
    c.showPage()
    draw_page2(c)

    c.save()
    print(f"Generated: {out_path}")


if __name__ == "__main__":
    main()
