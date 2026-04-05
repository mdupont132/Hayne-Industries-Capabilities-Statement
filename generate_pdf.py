#!/usr/bin/env python3
"""
Hayne Industries Capabilities Statement PDF Generator
Generates a polished, print-ready 2-page capabilities statement.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white, black, Color
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ─── Brand Colors ───
NAVY        = HexColor('#0F1E41')
DARK_NAVY   = HexColor('#08122A')
GOLD        = HexColor('#C6A358')
LIGHT_GOLD  = HexColor('#DCBE78')
WHITE       = HexColor('#FFFFFF')
LIGHT_GRAY  = HexColor('#F0F2F5')
MED_GRAY    = HexColor('#E0E3E8')
STEEL       = HexColor('#465569')
DARK_TEXT    = HexColor('#1A1A2E')
BODY_TEXT    = HexColor('#2D2D3F')
SUBTLE_BG   = HexColor('#F7F8FA')

PAGE_W, PAGE_H = letter  # 612 x 792
MARGIN = 0.5 * inch
CONTENT_W = PAGE_W - 2 * MARGIN

# ─── Paths ───
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(SCRIPT_DIR, 'assets')
OUTPUT_DIR = os.path.join(SCRIPT_DIR, 'outputs')
os.makedirs(OUTPUT_DIR, exist_ok=True)

HERO_IMG   = os.path.join(ASSETS_DIR, 'hero_construction.jpg')
PANEL_IMG  = os.path.join(ASSETS_DIR, 'side_panel.jpg')
LOGO_IMG   = os.path.join(ASSETS_DIR, 'shield_logo.png')
OUTPUT_PDF = os.path.join(OUTPUT_DIR, 'Hayne_Industries_Capabilities_Statement.pdf')

# ─── Register Fonts ───
FONT_DIR = '/usr/share/fonts/truetype/dejavu/'
try:
    pdfmetrics.registerFont(TTFont('DejaVu', os.path.join(FONT_DIR, 'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont('DejaVu-Bold', os.path.join(FONT_DIR, 'DejaVuSans-Bold.ttf')))
    pdfmetrics.registerFont(TTFont('DejaVu-Oblique', os.path.join(FONT_DIR, 'DejaVuSans-Oblique.ttf')))
    pdfmetrics.registerFont(TTFont('DejaVu-BoldOblique', os.path.join(FONT_DIR, 'DejaVuSans-BoldOblique.ttf')))
    FONT = 'DejaVu'
    FONT_BOLD = 'DejaVu-Bold'
    FONT_ITALIC = 'DejaVu-Oblique'
    FONT_BOLD_ITALIC = 'DejaVu-BoldOblique'
except:
    FONT = 'Helvetica'
    FONT_BOLD = 'Helvetica-Bold'
    FONT_ITALIC = 'Helvetica-Oblique'
    FONT_BOLD_ITALIC = 'Helvetica-BoldOblique'


def draw_header(c, page_num=1):
    """Branded header: logo + company name + gold accent bar."""
    header_h = 45
    y = PAGE_H - header_h

    # Navy header bar
    c.setFillColor(NAVY)
    c.rect(0, y, PAGE_W, header_h, fill=1, stroke=0)

    # Gold accent line below
    c.setFillColor(GOLD)
    c.rect(0, y - 3, PAGE_W, 3, fill=1, stroke=0)

    # Logo
    logo_h = 35
    logo_w = 29  # proportional
    logo_x = MARGIN
    logo_y = y + 5
    try:
        c.drawImage(LOGO_IMG, logo_x, logo_y, logo_w, logo_h, mask='auto')
    except:
        pass

    # Company name
    c.setFillColor(WHITE)
    c.setFont(FONT_BOLD, 16)
    c.drawString(logo_x + logo_w + 10, y + 16, "HAYNE INDUSTRIES")

    # Right side tagline
    c.setFont(FONT, 8)
    c.setFillColor(LIGHT_GOLD)
    c.drawRightString(PAGE_W - MARGIN, y + 18, "Post-Construction Cleaning Services")


def draw_footer(c, page_num=1):
    """Branded footer with contact info and accent bar."""
    footer_h = 28
    y = 0

    # Gold accent line on top
    c.setFillColor(GOLD)
    c.rect(0, footer_h, PAGE_W, 2, fill=1, stroke=0)

    # Navy footer bar
    c.setFillColor(NAVY)
    c.rect(0, y, PAGE_W, footer_h, fill=1, stroke=0)

    # Footer text
    c.setFillColor(HexColor('#B0B8C8'))
    c.setFont(FONT, 6.5)
    c.drawString(MARGIN, 10, "Hayne Industries  |  Woman-Owned Small Business (WOSB)  |  megan.ayala@hayneindustries.com  |  (240) 818-8987")
    c.drawRightString(PAGE_W - MARGIN, 10, f"Page {page_num}")


def draw_rounded_rect(c, x, y, w, h, radius=6, fill_color=None, stroke_color=None, stroke_width=0.5):
    """Draw a rounded rectangle."""
    p = c.beginPath()
    p.roundRect(x, y, w, h, radius)
    if fill_color:
        c.setFillColor(fill_color)
    if stroke_color:
        c.setStrokeColor(stroke_color)
        c.setLineWidth(stroke_width)
    c.drawPath(p, fill=1 if fill_color else 0, stroke=1 if stroke_color else 0)


def draw_section_header(c, text, y, width=None):
    """Draw a styled section header with gold left bar."""
    if width is None:
        width = CONTENT_W
    x = MARGIN

    # Background band
    c.setFillColor(NAVY)
    c.rect(x, y - 2, width, 22, fill=1, stroke=0)

    # Gold left accent
    c.setFillColor(GOLD)
    c.rect(x, y - 2, 4, 22, fill=1, stroke=0)

    # Text
    c.setFillColor(WHITE)
    c.setFont(FONT_BOLD, 10)
    c.drawString(x + 14, y + 4, text.upper())


def draw_text_paragraph(c, text, x, y, width, font=None, size=8.5, color=None, leading=12, align=TA_LEFT):
    """Draw a wrapped paragraph, return the height consumed."""
    if font is None:
        font = FONT
    if color is None:
        color = BODY_TEXT
    style = ParagraphStyle(
        'custom',
        fontName=font,
        fontSize=size,
        leading=leading,
        textColor=color,
        alignment=align,
    )
    p = Paragraph(text, style)
    pw, ph = p.wrap(width, 500)
    p.drawOn(c, x, y - ph)
    return ph


def page_one(c):
    """Page 1: Cover + Overview."""
    draw_header(c, 1)

    # ─── Hero Section (top third) ───
    hero_top = PAGE_H - 48
    hero_h = 210
    hero_y = hero_top - hero_h

    # Hero background image
    try:
        c.drawImage(HERO_IMG, 0, hero_y, PAGE_W, hero_h, preserveAspectRatio=False)
    except:
        c.setFillColor(DARK_NAVY)
        c.rect(0, hero_y, PAGE_W, hero_h, fill=1, stroke=0)

    # Dark overlay for text readability
    c.setFillColor(Color(0.04, 0.07, 0.16, alpha=0.55))
    c.rect(0, hero_y, PAGE_W, hero_h, fill=1, stroke=0)

    # Hero text
    hero_center_y = hero_y + hero_h // 2

    c.setFillColor(WHITE)
    c.setFont(FONT_BOLD, 32)
    c.drawCentredString(PAGE_W / 2, hero_center_y + 45, "HAYNE INDUSTRIES")

    c.setFillColor(LIGHT_GOLD)
    c.setFont(FONT, 14)
    c.drawCentredString(PAGE_W / 2, hero_center_y + 18, "Post-Construction Cleaning Services")

    # Gold divider line
    line_w = 180
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.line(PAGE_W/2 - line_w/2, hero_center_y + 8, PAGE_W/2 + line_w/2, hero_center_y + 8)

    # Tagline
    c.setFillColor(WHITE)
    c.setFont(FONT_ITALIC, 11)
    c.drawCentredString(PAGE_W / 2, hero_center_y - 14, "From Last Nail to First Impression.")

    # Gold bottom bar on hero
    c.setFillColor(GOLD)
    c.rect(0, hero_y, PAGE_W, 3, fill=1, stroke=0)

    # ─── Company Overview Section ───
    overview_y = hero_y - 18
    draw_section_header(c, "Company Overview", overview_y)

    overview_text = (
        "Hayne Industries is a <b>Woman-Owned Small Business (WOSB)</b> specializing in post-construction "
        "cleaning for commercial, federal, and residential construction projects — from debris removal through "
        "final occupancy-ready finishes. We bring years of hands-on experience, advanced disinfection technology, "
        "and a step-by-step process refined to deliver unmatched results across spaces of any size."
    )
    text_y = overview_y - 28
    ph = draw_text_paragraph(c, overview_text, MARGIN + 4, text_y, CONTENT_W - 8,
                             size=8.5, leading=13, align=TA_JUSTIFY)

    # ─── Why Hayne Industries — 3x2 Icon Grid ───
    grid_top = text_y - ph - 14
    draw_section_header(c, "Why Hayne Industries", grid_top)

    differentiators = [
        ("bolt", "Rapid Response", "Replies within 8 hours or less"),
        ("scale", "Any Scale", "Capable of 80,000+ sq ft projects"),
        ("shield", "Advanced Disinfection", "Electrostatic Atomizing Mister technology"),
        ("calendar", "Flexible Scheduling", "Built around your construction timeline"),
        ("check", "Inspect First", "We check before your client does"),
        ("trophy", "Proven Performance", "Federal, commercial & residential track record"),
    ]

    def draw_icon(c, icon_type, cx, cy, size=10):
        """Draw simple geometric icons."""
        c.saveState()
        if icon_type == "bolt":
            # Lightning bolt
            p = c.beginPath()
            p.moveTo(cx + 2, cy + size)
            p.lineTo(cx - 3, cy + 1)
            p.lineTo(cx + 1, cy + 1)
            p.lineTo(cx - 2, cy - size)
            p.lineTo(cx + 5, cy - 1)
            p.lineTo(cx + 1, cy - 1)
            p.close()
            c.setFillColor(GOLD)
            c.drawPath(p, fill=1, stroke=0)
        elif icon_type == "scale":
            # Ruler / square
            c.setStrokeColor(GOLD)
            c.setLineWidth(1.5)
            c.rect(cx - size, cy - size, size * 2, size * 2, fill=0, stroke=1)
            # Tick marks
            for i in range(4):
                ty = cy - size + i * (size * 2 / 4)
                c.line(cx - size, ty, cx - size + 4, ty)
            c.setFillColor(GOLD)
            c.setFont(FONT_BOLD, 7)
            c.drawCentredString(cx + 1, cy - 3, "80K")
        elif icon_type == "shield":
            # Shield with plus (disinfection)
            p = c.beginPath()
            p.moveTo(cx, cy + size)
            p.lineTo(cx + size - 2, cy + size - 3)
            p.lineTo(cx + size - 2, cy - 2)
            p.lineTo(cx, cy - size)
            p.lineTo(cx - size + 2, cy - 2)
            p.lineTo(cx - size + 2, cy + size - 3)
            p.close()
            c.setFillColor(GOLD)
            c.drawPath(p, fill=1, stroke=0)
            c.setStrokeColor(NAVY)
            c.setLineWidth(1.5)
            c.line(cx, cy + 5, cx, cy - 5)
            c.line(cx - 4, cy, cx + 4, cy)
        elif icon_type == "calendar":
            # Calendar
            c.setFillColor(GOLD)
            c.rect(cx - size + 1, cy - size + 3, size * 2 - 2, size * 2 - 3, fill=1, stroke=0)
            c.setFillColor(NAVY)
            c.rect(cx - size + 1, cy + size - 5, size * 2 - 2, 5, fill=1, stroke=0)
            # Grid dots
            c.setFillColor(NAVY)
            for row in range(3):
                for col in range(3):
                    dx = cx - 5 + col * 5
                    dy = cy + 2 - row * 5
                    c.circle(dx, dy, 1.2, fill=1, stroke=0)
        elif icon_type == "check":
            # Checkmark in circle
            c.setFillColor(GOLD)
            c.circle(cx, cy, size, fill=1, stroke=0)
            p = c.beginPath()
            p.moveTo(cx - 5, cy)
            p.lineTo(cx - 1, cy - 5)
            p.lineTo(cx + 6, cy + 5)
            c.setStrokeColor(NAVY)
            c.setLineWidth(2)
            c.drawPath(p, fill=0, stroke=1)
        elif icon_type == "trophy":
            # Trophy cup
            c.setFillColor(GOLD)
            # Cup body
            p = c.beginPath()
            p.moveTo(cx - 6, cy + size - 2)
            p.lineTo(cx + 6, cy + size - 2)
            p.lineTo(cx + 4, cy)
            p.lineTo(cx - 4, cy)
            p.close()
            c.drawPath(p, fill=1, stroke=0)
            # Stem
            c.rect(cx - 1.5, cy - 4, 3, 4, fill=1, stroke=0)
            # Base
            c.rect(cx - 5, cy - size + 2, 10, 3, fill=1, stroke=0)
            # Handles
            c.setStrokeColor(GOLD)
            c.setLineWidth(1.2)
            c.arc(cx + 5, cy + 1, cx + 10, cy + size - 3, 270, 180)
            c.arc(cx - 10, cy + 1, cx - 5, cy + size - 3, 90, 180)
        c.restoreState()

    cols = 3
    box_w = (CONTENT_W - 20) / cols
    box_h = 70
    start_y = grid_top - 32

    for idx, (icon, title, desc) in enumerate(differentiators):
        col = idx % cols
        row = idx // cols
        bx = MARGIN + col * (box_w + 10)
        by = start_y - row * (box_h + 8)

        # Box background with subtle border
        draw_rounded_rect(c, bx, by - box_h, box_w, box_h,
                          radius=5, fill_color=SUBTLE_BG, stroke_color=MED_GRAY, stroke_width=0.7)

        # Gold left accent
        c.setFillColor(GOLD)
        c.rect(bx, by - box_h, 3, box_h, fill=1, stroke=0)

        # Draw geometric icon
        draw_icon(c, icon, bx + 22, by - 22, size=10)

        # Title
        c.setFont(FONT_BOLD, 9)
        c.setFillColor(NAVY)
        c.drawString(bx + 12, by - 40, title)

        # Description
        c.setFont(FONT, 7)
        c.setFillColor(STEEL)
        c.drawString(bx + 12, by - 53, desc)

    # ─── Bottom accent band ───
    c.setFillColor(GOLD)
    c.rect(0, 30, PAGE_W, 2, fill=1, stroke=0)

    draw_footer(c, 1)


def page_two(c):
    """Page 2: Services, Past Performance & Contact."""
    draw_header(c, 2)

    content_top = PAGE_H - 58

    # ─── Core Services (left column with right panel) ───
    services_y = content_top
    left_w = CONTENT_W * 0.60
    right_w = CONTENT_W * 0.37
    right_x = MARGIN + left_w + CONTENT_W * 0.03

    draw_section_header(c, "Core Services", services_y, width=left_w)

    services = [
        "Debris removal, waste sorting & site disposal",
        "Full surface cleaning: floors, walls, ceilings, fixtures",
        "Window, glass & frame detail cleaning",
        "Bathroom, kitchen & high-touch surface sanitization",
        "Floor waxing, polishing, carpet cleaning (wet/dry)",
        "Power washing — exteriors, loading docks, entryways",
        "HVAC vent, light fixture & trim dusting",
        "Final quality inspection walk-through",
        "Specialty: post-move and post-event cleanup available",
    ]

    sy = services_y - 28
    for i, svc in enumerate(services):
        row_y = sy - i * 16
        # Alternating row shading
        if i % 2 == 0:
            c.setFillColor(SUBTLE_BG)
            c.rect(MARGIN, row_y - 4, left_w, 15, fill=1, stroke=0)
        # Gold bullet
        c.setFillColor(GOLD)
        c.circle(MARGIN + 8, row_y + 3, 2.5, fill=1, stroke=0)
        # Text
        c.setFont(FONT, 7.5)
        c.setFillColor(BODY_TEXT)
        c.drawString(MARGIN + 18, row_y, svc)

    # Right side panel image
    panel_top = services_y + 1
    panel_h = 172
    try:
        c.drawImage(PANEL_IMG, right_x, panel_top - panel_h, right_w, panel_h,
                     preserveAspectRatio=False)
    except:
        c.setFillColor(NAVY)
        c.rect(right_x, panel_top - panel_h, right_w, panel_h, fill=1, stroke=0)

    # ─── Facilities We Serve ───
    fac_y = services_y - 175
    draw_section_header(c, "Facilities We Serve", fac_y)

    facilities_left = [
        "Office Buildings",
        "Hospitals & Medical Facilities",
        "Fire Stations",
        "Hotels & Conference Centers",
        "Military Installations",
    ]
    facilities_right = [
        "Federal Buildings",
        "Restaurants & Retail Conversions",
        "Residential & Apartment Complexes",
        "Warehouses & Industrial Spaces",
    ]

    fy = fac_y - 26
    half_w = CONTENT_W / 2
    for i, fac in enumerate(facilities_left):
        c.setFillColor(GOLD)
        c.circle(MARGIN + 8, fy - i * 13 + 3, 2, fill=1, stroke=0)
        c.setFont(FONT, 7.5)
        c.setFillColor(BODY_TEXT)
        c.drawString(MARGIN + 18, fy - i * 13, fac)

    for i, fac in enumerate(facilities_right):
        c.setFillColor(GOLD)
        c.circle(MARGIN + half_w + 8, fy - i * 13 + 3, 2, fill=1, stroke=0)
        c.setFont(FONT, 7.5)
        c.setFillColor(BODY_TEXT)
        c.drawString(MARGIN + half_w + 18, fy - i * 13, fac)

    # ─── Past Performance ───
    pp_y = fac_y - 100
    draw_section_header(c, "Past Performance", pp_y)

    performances = [
        ("Doyon Construction Cleanup", "U.S. Army, Fort Detrick, MD (2024)",
         "Full post-construction cleanup including debris removal, surface cleaning, window detailing, floor care, bathroom/kitchen sanitization, and final quality walk-through for occupancy readiness."),
        ("Bank-to-Restaurant Conversion", "Baltimore, MD (2024)",
         "Post-demolition and post-construction cleaning of a full commercial conversion — cleared residue, prepped surfaces for final finishes, delivered a guest-ready dining establishment."),
        ("Residential Reconstruction", "Brooklyn, MD (2023)",
         "Multi-phase construction cleanup across a full ground-up residential rebuild through to move-in-ready finish on all apartments and common areas."),
        ("Dept. of the Army", "Fort Detrick, MD (Jan 2022–Present)",
         "Ongoing 3x/week cleaning contract — carpets, floors, kitchens, bathrooms, and deep sanitization via electrostatic sprayer."),
        ("Warner Construction", "Frederick, MD (Dec 2021–Present)",
         "Long-term post-construction cleaning across hospitals, fire stations, and municipal buildings — full-scope floor, surface, window, and sanitization services."),
    ]

    card_y = pp_y - 28
    card_h = 42
    card_gap = 4

    for i, (proj, loc, desc) in enumerate(performances):
        cy = card_y - i * (card_h + card_gap)

        # Card background
        bg = SUBTLE_BG if i % 2 == 0 else WHITE
        draw_rounded_rect(c, MARGIN, cy - card_h, CONTENT_W, card_h,
                          radius=3, fill_color=bg, stroke_color=MED_GRAY, stroke_width=0.4)

        # Gold left accent
        c.setFillColor(GOLD)
        c.rect(MARGIN, cy - card_h, 3, card_h, fill=1, stroke=0)

        # Timeline number circle
        circle_x = MARGIN + 16
        circle_y = cy - card_h / 2
        c.setFillColor(NAVY)
        c.circle(circle_x, circle_y, 8, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont(FONT_BOLD, 7)
        c.drawCentredString(circle_x, circle_y - 3, str(i + 1))

        # Project title + location
        text_x = MARGIN + 32
        c.setFont(FONT_BOLD, 8)
        c.setFillColor(NAVY)
        c.drawString(text_x, cy - 12, proj)

        c.setFont(FONT, 6.5)
        c.setFillColor(STEEL)
        c.drawString(text_x + c.stringWidth(proj, FONT_BOLD, 8) + 8, cy - 12, f"— {loc}")

        # Description (truncated to fit)
        c.setFont(FONT, 6.5)
        c.setFillColor(BODY_TEXT)
        # Simple text wrapping
        max_chars = 115
        if len(desc) > max_chars:
            line1 = desc[:max_chars]
            last_space = line1.rfind(' ')
            if last_space > 0:
                line1 = desc[:last_space]
            line2 = desc[len(line1):].strip()
            c.drawString(text_x, cy - 24, line1)
            c.drawString(text_x, cy - 33, line2[:max_chars])
        else:
            c.drawString(text_x, cy - 24, desc)

    # ─── Janitorial Services Callout ───
    jan_y = card_y - 5 * (card_h + card_gap) - 12
    callout_h = 32

    # Callout box with gold left border
    draw_rounded_rect(c, MARGIN, jan_y - callout_h, CONTENT_W, callout_h,
                      radius=3, fill_color=HexColor('#FDF8EE'), stroke_color=LIGHT_GOLD, stroke_width=0.6)
    c.setFillColor(GOLD)
    c.rect(MARGIN, jan_y - callout_h, 4, callout_h, fill=1, stroke=0)

    callout_text = (
        "<i>In addition to post-construction cleaning, Hayne Industries provides ongoing janitorial and "
        "facility maintenance services including scheduled office cleaning, restroom sanitation, floor care, "
        "and surface disinfection for commercial and federal clients.</i>"
    )
    style = ParagraphStyle('callout', fontName=FONT_ITALIC, fontSize=6.5, leading=9,
                           textColor=STEEL, alignment=TA_LEFT)
    p = Paragraph(callout_text, style)
    pw, ph = p.wrap(CONTENT_W - 18, 60)
    p.drawOn(c, MARGIN + 12, jan_y - callout_h + 4)

    # ─── Contact Section (full-width branded band) ───
    contact_h = 58
    contact_y = 30  # just above footer

    # Navy background
    c.setFillColor(NAVY)
    c.rect(0, contact_y, PAGE_W, contact_h, fill=1, stroke=0)

    # Gold top accent
    c.setFillColor(GOLD)
    c.rect(0, contact_y + contact_h, PAGE_W, 3, fill=1, stroke=0)

    # Contact heading
    c.setFont(FONT_BOLD, 10)
    c.setFillColor(GOLD)
    c.drawCentredString(PAGE_W / 2, contact_y + contact_h - 16, "CONTACT US")

    # Contact details - two rows
    c.setFont(FONT, 7.5)
    c.setFillColor(WHITE)
    row1_y = contact_y + contact_h - 30
    row2_y = contact_y + contact_h - 42

    # Row 1
    c.drawCentredString(PAGE_W / 2, row1_y,
        "Point of Contact: Megan Ayala — Procurement & Operations   |   "
        "Email: megan.ayala@hayneindustries.com   |   Phone: (240) 818-8987")

    # Row 2
    c.setFillColor(LIGHT_GOLD)
    c.setFont(FONT, 7)
    c.drawCentredString(PAGE_W / 2, row2_y,
        "Coverage: Serving the Continental United States   |   Entity: Woman-Owned Small Business (WOSB)")

    draw_footer(c, 2)


def main():
    c = canvas.Canvas(OUTPUT_PDF, pagesize=letter)
    c.setTitle("Hayne Industries — Capabilities Statement")
    c.setAuthor("Hayne Industries")
    c.setSubject("Post-Construction Cleaning Services — Capabilities Statement")

    # Page 1
    page_one(c)
    c.showPage()

    # Page 2
    page_two(c)
    c.showPage()

    c.save()
    print(f"PDF generated: {OUTPUT_PDF}")
    print(f"File size: {os.path.getsize(OUTPUT_PDF):,} bytes")


if __name__ == '__main__':
    main()
