from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def create_egypt_itinerary_pdf(filename):
    doc = SimpleDocTemplate(filename, pagesize=A4,
                            rightMargin=20*mm, leftMargin=20*mm,
                            topMargin=20*mm, bottomMargin=20*mm)

    elements = []
    styles = getSampleStyleSheet()

    # --- Custom Colors ---
    ROYAL_BLUE = colors.HexColor("#003366")
    SAND_GOLD = colors.HexColor("#C5A059")
    LIGHT_GREY = colors.HexColor("#F2F2F2")
    TEXT_GREY = colors.HexColor("#333333")

    # --- Custom Styles ---
    # Title
    style_title = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=ROYAL_BLUE,
        alignment=TA_CENTER,
        spaceAfter=10,
        fontName='Helvetica-Bold'
    )

    # Subtitle
    style_subtitle = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=TEXT_GREY,
        alignment=TA_CENTER,
        spaceAfter=20
    )

    # Section Headers (Phase 1, Phase 2, etc.)
    style_section_header = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.white,
        backColor=ROYAL_BLUE,
        borderPadding=8,
        spaceBefore=12,
        spaceAfter=12,
        fontName='Helvetica-Bold'
    )

    # Day Headers
    style_day_header = ParagraphStyle(
        'DayHeader',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=SAND_GOLD,
        spaceBefore=10,
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )

    # Normal Text
    style_body = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontSize=10,
        textColor=TEXT_GREY,
        leading=14,
        spaceAfter=4
    )

    # Bullet Points
    style_bullet = ParagraphStyle(
        'BulletPoint',
        parent=styles['Normal'],
        fontSize=10,
        textColor=TEXT_GREY,
        leading=14,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=2
    )

    # Urgent/Alert Text
    style_alert = ParagraphStyle(
        'AlertText',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.red,
        fontName='Helvetica-Bold',
        leading=14,
        leftIndent=15
    )

    # --- Content Building Blocks ---

    # 1. Title Page Area
    elements.append(Paragraph("EGYPT TRIP ITINERARY", style_title))
    elements.append(Paragraph("December 18 – 29, 2025 | 2 Travelers", style_subtitle))
    elements.append(Spacer(1, 10))

    # 2. Overview Table
    data_overview = [
        ["DATES", "LOCATION", "KEY HIGHLIGHTS", "ACCOMMODATION"],
        ["Dec 18-20", "Cairo", "Giza Pyramids, Sphinx, Saqqara", "Cairo Hotel"],
        ["Dec 21-22", "Aswan", "Philae Temple, Felucca Ride", "Aswan Hotel"],
        ["Dec 23-25", "Nile Cruise", "Abu Simbel, Kom Ombo, Edfu", "Cruise Ship"],
        ["Dec 26-29", "Cairo", "Luxor Temples, Old Cairo", "Cairo Hotel"],
    ]

    t_overview = Table(data_overview, colWidths=[25*mm, 25*mm, 70*mm, 40*mm])
    t_overview.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), ROYAL_BLUE),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [LIGHT_GREY, colors.white]),
    ]))
    elements.append(t_overview)
    elements.append(Spacer(1, 20))

    # --- Phase 1 ---
    elements.append(Paragraph("PHASE 1: ANCIENT CAIRO", style_section_header))
    elements.append(Paragraph("<b>Base:</b> Cairo Hotel (3 Nights)", style_body))

    # Day 1
    elements.append(Paragraph("Day 1: Arrival (Wed, Dec 18)", style_day_header))
    elements.append(Paragraph("• <b>Arrive:</b> Cairo International Airport (CAI).", style_bullet))
    elements.append(Paragraph("• <b>Transfer:</b> 30–60 mins to hotel (Pre-booked recommended).", style_bullet))
    elements.append(Paragraph("• <b>Check-in:</b> 3:00 PM.", style_bullet))
    elements.append(Paragraph("• <b>Evening:</b> Rest or casual walk at Khan El Khalili Bazaar.", style_bullet))

    # Day 2
    elements.append(Paragraph("Day 2: The Giza Complex (Thu, Dec 19)", style_day_header))
    elements.append(Paragraph("• <b>Wake:</b> 7:00 AM.", style_bullet))
    elements.append(Paragraph("• <b>Morning (8am-12pm):</b> Explore the Great Pyramids (Khufu, Khafre, Menkaure) and the Great Sphinx.", style_bullet))
    elements.append(Paragraph("• <b>Afternoon:</b> Grand Egyptian Museum (2pm-5pm).", style_bullet))
    elements.append(Paragraph("• <b>Optional:</b> Sound & Light Show at 7:30 PM.", style_bullet))

    # Day 3
    elements.append(Paragraph("Day 3: Pyramid Evolution (Fri, Dec 20)", style_day_header))
    elements.append(Paragraph("• <b>Wake:</b> 7:30 AM.", style_bullet))
    elements.append(Paragraph("• <b>Morning (Saqqara):</b> Step Pyramid of Djoser, Pyramid of Unas, Pyramid of Teti.", style_bullet))
    elements.append(Paragraph("• <b>Afternoon (Dahshur):</b> Red Pyramid (climb inside) & Bent Pyramid.", style_bullet))

    elements.append(Spacer(1, 10))

    # --- Phase 2 ---
    elements.append(Paragraph("PHASE 2: ASWAN & THE SOUTH", style_section_header))
    elements.append(Paragraph("<b>Base:</b> Aswan Hotel (2 Nights)", style_body))

    # Day 4
    elements.append(Paragraph("Day 4: Flight to Aswan (Sat, Dec 21)", style_day_header))
    elements.append(Paragraph("• <b>Morning:</b> Islamic Cairo (Citadel & Mohamed Ali Mosque).", style_bullet))
    elements.append(Paragraph("• <b>Flight:</b> Depart Cairo ~2:00 PM -> Arrive Aswan 3:30 PM.", style_bullet))
    elements.append(Paragraph("• <b>Evening:</b> Check-in and walk the Aswan Corniche at sunset.", style_bullet))

    # Day 5
    elements.append(Paragraph("Day 5: Aswan Highlights (Sun, Dec 22)", style_day_header))
    elements.append(Paragraph("• <b>Morning:</b> Philae Temple (boat access), High Dam, Unfinished Obelisk.", style_bullet))
    elements.append(Paragraph("• <b>Afternoon:</b> Relaxing Felucca sailboat ride on the Nile (4pm-6pm).", style_bullet))

    elements.append(PageBreak())

    # --- Phase 3 ---
    elements.append(Paragraph("PHASE 3: THE NILE CRUISE", style_section_header))
    elements.append(Paragraph("<b>Base:</b> Cruise Ship (3 Nights)", style_body))

    # Day 6
    elements.append(Paragraph("Day 6: The Great Temple (Mon, Dec 23)", style_day_header))
    elements.append(Paragraph("⚠️ ALERT: Early Wake up at 3:30 AM for convoy.", style_alert))
    elements.append(Paragraph("• <b>Morning:</b> Drive 3 hours to Abu Simbel. Visit Great Temple of Ramses II & Nefertari.", style_bullet))
    elements.append(Paragraph("• <b>Check-in:</b> Board Nile Cruise at 3:00 PM.", style_bullet))
    elements.append(Paragraph("• <b>Sail:</b> Depart Aswan, sailing North.", style_bullet))

    # Day 7
    elements.append(Paragraph("Day 7: Temples on the River (Tue, Dec 24)", style_day_header))
    elements.append(Paragraph("• <b>Morning:</b> Kom Ombo Temple (Crocodile God).", style_bullet))
    elements.append(Paragraph("• <b>Afternoon:</b> Edfu Temple (Horse carriage ride).", style_bullet))
    elements.append(Paragraph("• <b>Evening:</b> Pass through Esna Lock; sail to Luxor.", style_bullet))

    # Day 8
    elements.append(Paragraph("Day 8: Luxor West Bank (Wed, Dec 25)", style_day_header))
    elements.append(Paragraph("• <b>Morning:</b> Valley of the Kings (3-4 tombs), Hatshepsut Temple, Colossi of Memnon.", style_bullet))
    elements.append(Paragraph("• <b>Evening:</b> Dinner on board (Ship docked in Luxor).", style_bullet))

    elements.append(Spacer(1, 10))

    # --- Phase 4 ---
    elements.append(Paragraph("PHASE 4: RETURN TO CAIRO", style_section_header))
    elements.append(Paragraph("<b>Base:</b> Cairo Hotel (3 Nights)", style_body))

    # Day 9
    elements.append(Paragraph("Day 9: Luxor East Bank to Cairo (Thu, Dec 26)", style_day_header))
    elements.append(Paragraph("• <b>Morning:</b> Karnak Temple Complex (Massive site, go early at 6:30 AM).", style_bullet))
    elements.append(Paragraph("• <b>Afternoon:</b> Luxor Temple and check-out.", style_bullet))
    elements.append(Paragraph("• <b>Flight:</b> Depart Luxor ~9:00 PM -> Arrive Cairo 10:00 PM.", style_bullet))

    # Day 10
    elements.append(Paragraph("Day 10: Cairo Culture (Fri, Dec 27)", style_day_header))
    elements.append(Paragraph("• <b>Morning:</b> Coptic Cairo (Hanging Church, Synagogue).", style_bullet))
    elements.append(Paragraph("• <b>Afternoon:</b> Shopping at City Stars Mall or Khan El Khalili.", style_bullet))
    elements.append(Paragraph("• <b>Dinner:</b> Farewell dinner at Cairo Tower.", style_bullet))

    # Day 11-12
    elements.append(Paragraph("Days 11-12: Departure (Sat/Sun, Dec 28-29)", style_day_header))
    elements.append(Paragraph("• <b>Day 11:</b> Buffer day / Alexandria day trip.", style_bullet))
    elements.append(Paragraph("• <b>Day 12:</b> Final departure. Arrive at airport 3 hours early.", style_bullet))

    elements.append(Spacer(1, 20))

    # --- Budget & Logistics ---
    elements.append(Paragraph("BUDGET & LOGISTICS", style_section_header))

    # Budget Table
    data_budget = [
        ["CATEGORY", "ESTIMATED COST (PP)", "NOTES"],
        ["Intl Flights", "$800 - $1,500", "Book ASAP"],
        ["Domestic Flights", "$150 - $250", "CAI-ASW & LXR-CAI"],
        ["Hotels (8 nts)", "$600 - $1,200", "Cairo & Aswan"],
        ["Nile Cruise (3 nts)", "$400 - $800", "Includes meals"],
        ["Tours/Fees", "$550 - $850", "Includes Abu Simbel"],
        ["TOTAL", "$3,000 - $5,400", "Per Person"],
    ]

    t_budget = Table(data_budget, colWidths=[40*mm, 45*mm, 75*mm])
    t_budget.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), SAND_GOLD),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, LIGHT_GREY]),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'), # Make total bold
    ]))
    elements.append(t_budget)
    elements.append(Spacer(1, 15))

    # Checklist
    elements.append(Paragraph("Action Checklist:", style_day_header))
    checklist_items = [
        "Book International & Domestic Flights (EgyptAir/Nile Air)",
        "Book Nile Cruise (Aswan to Luxor, Dec 23-26)",
        "Reserve Hotels (Cairo: 6 nights, Aswan: 2 nights)",
        "Confirm Abu Simbel Convoy/Driver",
        "Pack: Sunscreen, Power Adapter (Type C/F), Modest Clothing"
    ]

    for item in checklist_items:
        elements.append(Paragraph(f"□ {item}", style_bullet))

    doc.build(elements)

create_egypt_itinerary_pdf("Egypt_Trip_Itinerary_2025.pdf")
