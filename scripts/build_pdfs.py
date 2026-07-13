#!/usr/bin/env python3
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LOGO = ROOT / "assets" / "brand" / "k18-logo-purple-dark.png"
PAGE_W, PAGE_H = letter

INK = colors.HexColor("#231F20")
BLACK = colors.HexColor("#000000")
WHITE = colors.white
PURPLE = colors.HexColor("#6450BB")
PURPLE_LIVE = colors.HexColor("#655DC6")
LAVENDER = colors.HexColor("#ECEAFF")
MUTED = colors.HexColor("#5F5A64")
LINE = colors.HexColor("#D9D6E3")
SURFACE = colors.HexColor("#F4F3F8")
GREEN = colors.HexColor("#237863")
RED = colors.HexColor("#BD465E")

CONTACT = "Pittsburgh, Pennsylvania  |  412.287.8640  |  russelldudek@gmail.com"
CONTACT_2 = "linkedin.com/in/russelldudek  |  russelldudek.github.io/K18/"
DISCLAIMER = "Independent candidate work by Russell Dudek. Not an official K18 publication; no endorsement implied."


def para_style(size=9, leading=None, color=INK, font="Helvetica", space_after=0, left=0, bullet_indent=0):
    return ParagraphStyle(
        name=f"s-{size}-{leading}-{font}-{left}",
        fontName=font,
        fontSize=size,
        leading=leading or size * 1.35,
        textColor=color,
        alignment=TA_LEFT,
        spaceAfter=space_after,
        leftIndent=left,
        bulletIndent=bullet_indent,
        allowWidows=0,
        allowOrphans=0,
    )


def draw_para(c, text, x, y, width, size=9, leading=None, color=INK, font="Helvetica", gap=5):
    p = Paragraph(text, para_style(size=size, leading=leading, color=color, font=font))
    _, height = p.wrap(width, PAGE_H)
    p.drawOn(c, x, y - height)
    return y - height - gap


def draw_bullets(c, items, x, y, width, size=8.2, leading=10.2, gap=2.2, bullet_color=PURPLE):
    for item in items:
        c.setFillColor(bullet_color)
        c.circle(x + 2.5, y - size * .65, 1.4, fill=1, stroke=0)
        y = draw_para(c, item, x + 10, y, width - 10, size=size, leading=leading, gap=gap)
    return y


def draw_rule(c, x, y, width, color=LINE, weight=.7):
    c.setStrokeColor(color)
    c.setLineWidth(weight)
    c.line(x, y, x + width, y)


def draw_section(c, text, x, y, width):
    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(x, y, text.upper())
    draw_rule(c, x, y - 5, width, PURPLE, 1.2)
    return y - 15


def draw_logo(c, x=474, y=724, width=82):
    height = width * 195 / 316
    c.drawImage(ImageReader(str(LOGO)), x, y, width=width, height=height, mask="auto", preserveAspectRatio=True)


def configure(c, title, subject):
    c.setTitle(title)
    c.setAuthor("Russell Dudek")
    c.setSubject(subject)
    c.setKeywords("K18, AI enablement, candidate vision, Russell Dudek")


def draw_header(c, title, subtitle, page_no, total, contact=True):
    c.setFillColor(BLACK)
    c.rect(0, PAGE_H - 12, PAGE_W, 12, fill=1, stroke=0)
    c.setFillColor(PURPLE)
    c.rect(0, PAGE_H - 18, PAGE_W, 6, fill=1, stroke=0)
    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 7.4)
    c.drawString(44, 750, subtitle.upper())
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(44, 724, title)
    draw_logo(c)
    if contact:
        c.setFont("Helvetica", 7.2)
        c.setFillColor(MUTED)
        c.drawString(44, 704, CONTACT)
        c.drawString(44, 693, CONTACT_2)
    draw_rule(c, 44, 682 if contact else 700, 524, PURPLE, 2.2)
    return 668 if contact else 684


def draw_footer(c, page_no, total, left=DISCLAIMER):
    draw_rule(c, 44, 37, 524, LINE, .7)
    c.setFont("Helvetica", 6.3)
    c.setFillColor(MUTED)
    c.drawString(44, 25, left)
    page = f"{page_no} / {total}"
    c.drawRightString(568, 25, page)


def draw_experience(c, x, y, width, company, dates, title, bullets, size=8.55):
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 9.8)
    c.drawString(x, y, company)
    c.setFont("Courier", 7.0)
    c.setFillColor(MUTED)
    c.drawRightString(x + width, y, dates)
    y -= 13
    c.setFont("Helvetica-Bold", 7.7)
    c.setFillColor(PURPLE)
    c.drawString(x, y, title)
    y -= 10
    y = draw_bullets(c, bullets, x, y, width, size=size, leading=size * 1.34, gap=2.2)
    return y - 7


def resume_pdf():
    path = DOCS / "Russell-Dudek-K18-Resume.pdf"
    c = canvas.Canvas(str(path), pagesize=letter, pageCompression=1)
    configure(c, "Russell Dudek | K18 Role-Aligned Resume", "Two-page role-aligned resume for K18 AI Enablement & Solutions Lead")

    y = draw_header(c, "Russell Dudek", "AI Enablement & Operating Transformation Leader", 1, 2)
    c.setFillColor(PURPLE)
    c.rect(44, y - 53, 524, 53, fill=1, stroke=0)
    y = draw_para(
        c,
        "<b>Operator-technologist</b> who makes complex work visible, connects technical and business teams, and builds operating mechanisms that turn emerging technology into adopted, measurable outcomes. Brings current AI-first operating transformation, agentic workflow design, scaled operations, and high-reliability engineering leadership to K18's hands-on mandate.",
        56, y - 10, 500, size=8.5, leading=11.2, color=WHITE, gap=0
    )

    left_x, left_w = 44, 365
    right_x, right_w = 430, 138
    left_y = draw_section(c, "Relevant experience", left_x, y - 14, left_w)
    left_y = draw_experience(c, left_x, left_y, left_w, "Vape-Jet", "2025–Present", "Director of Operations", [
        "Leads AI-first operating transformation across production, purchasing, quality, customer success, support, engineering issue flow, ERP/Odoo, Jira, HubSpot, Slack, telemetry, and AI-assisted workflows.",
        "Connects factory, field, customer, and machine-fleet signals into prioritized work, earlier risk detection, cleaner handoffs, dashboards, standard work, training, and accountability.",
        "Works in a software-enabled robotics and machine-vision environment with approximately 1,000 fielded robots informing support and operating feedback loops."
    ])
    left_y = draw_experience(c, left_x, left_y, left_w, "DudeWorth", "2017–Present", "Founder / AI and Automation Advisor", [
        "Develops AI-readiness and opportunity frameworks spanning business value, feasibility, data readiness, governance, adoption burden, reuse, and time-to-value.",
        "Designs agentic workflow patterns using structured context, retrieval, AI agents, human judgment, escalation, decision records, evaluation, and governance rails.",
        "Advises on AI-enabled operations, logistics technology, warehouse automation, transportation systems, network analysis, and workflow design."
    ])
    left_y = draw_experience(c, left_x, left_y, left_w, "Amazon", "2014–2018", "Operations Management / Site Leader", [
        "Led launch and execution for Amazon Prime Pittsburgh in a 24/7 environment supporting approximately five million second-day orders annually.",
        "Built leadership routines, labor planning, throughput visibility, escalation paths, standard work, and operating mechanisms.",
        "Applied Lean and Gemba practices across safety, quality, throughput, customer experience, and team engagement."
    ])
    left_y = draw_experience(c, left_x, left_y, left_w, "Compunetics", "2000–2013", "Director of Operations and Engineering Management", [
        "Progressed through R&D program management, production management, strategic acquisition, operations management, and director-level leadership.",
        "Led engineering, manufacturing, quality, customer delivery, and complex technical programs in advanced electronics and high-reliability environments.",
        "Built quality systems, standard work, root-cause practices, performance measures, and process controls."
    ], size=8.25)

    right_y = draw_section(c, "Role capabilities", right_x, y - 14, right_w)
    capabilities = [
        "Use-case discovery & prioritization", "Agentic workflow design", "Concept-to-solution translation",
        "Human authority boundaries", "Adoption mechanisms", "Evaluation & governance",
        "Operating metrics", "Technical-business communication"
    ]
    for cap in capabilities:
        c.setFillColor(LAVENDER)
        c.rect(right_x, right_y - 25, right_w, 23, fill=1, stroke=0)
        c.setFillColor(PURPLE)
        c.rect(right_x, right_y - 25, 3, 23, fill=1, stroke=0)
        right_y = draw_para(c, f"<b>{cap}</b>", right_x + 9, right_y - 7, right_w - 14, size=7.35, leading=9.0, gap=6)
    right_y = draw_section(c, "Technical toolkit", right_x, right_y - 2, right_w)
    right_y = draw_para(c, "Agentic AI · LLM workflows · RAG patterns · Human-in-the-loop design · Python · SQL · JavaScript · TensorFlow · Tableau · APIs and data workflows · ERP/Odoo · Jira · Confluence · HubSpot · Slack", right_x, right_y, right_w, size=7.35, leading=9.8, gap=9)
    right_y = draw_section(c, "K18 fit thesis", right_x, right_y, right_w)
    right_y = draw_para(c, "AI should earn its place through five explicit bonds: value, data readiness, human authority, production ownership, and adoption.", right_x, right_y, right_w, size=7.5, leading=10.1, gap=8)
    c.setFillColor(LAVENDER)
    c.rect(44, 55, 524, 82, fill=1, stroke=0)
    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(56, 122, "OPERATING POSTURE")
    for x, heading, body in [
        (56, "Start with work", "Bound the decision and measurable baseline."),
        (226, "Build to learn", "Preserve source, evaluation, authority, and stop conditions."),
        (396, "Stay through adoption", "Measure retained behavior—not demo applause.")
    ]:
        draw_para(c, f"<b>{heading}</b><br/>{body}", x, 108, 148, size=7.5, leading=10.2, gap=0)
    draw_footer(c, 1, 2, "K18 AI Enablement candidate vision · Independent work by Russell Dudek")
    c.showPage()

    y = draw_header(c, "Russell Dudek", "Experience, education & technical foundation", 2, 2)
    left_y = draw_section(c, "Complementary experience", left_x, y, left_w)
    left_y = draw_experience(c, left_x, left_y, left_w, "Cardinal Building Products", "2021–2023", "Regional Director", [
        "Built the company's first remote regional operation.",
        "Modernized distributed customer, CRM, commercial, fulfillment, logistics, digital marketing, SEO, and online-buying workflows.",
        "Advanced AI-enhanced transportation-management and route-planning concepts."
    ], size=8.9)
    left_y = draw_experience(c, left_x, left_y, left_w, "ZeusVu", "2018–2022", "Chief Pilot, Autonomous Systems and Aerial Data Operations", [
        "Led regulated drone operations across medical, energy, logistics, real-estate, and restricted-airspace contexts with a 100% safety record and no FAA incidents.",
        "Developed TensorFlow-based concepts for automated aerial inventory and computer-vision-enabled field intelligence.",
        "Designed medical drone delivery and chain-of-custody concepts connecting technology, risk, stakeholders, and governed execution."
    ], size=8.75)
    left_y = draw_experience(c, left_x, left_y, left_w, "Enviro Social Capital", "2014–2017", "Chairman of the Board", [
        "Co-founded and led a public-private impact initiative focused on sustainable infrastructure, green finance, and civic transformation.",
        "Helped shape and evaluate a $200 million Social Impact Bond feasibility concept for Pittsburgh sewage and green-infrastructure improvement."
    ], size=8.75)
    left_y = draw_experience(c, left_x, left_y, left_w, "IEEE", "2012–2016", "CMPT and EDS Pittsburgh Chapter Chair", [
        "Led regional technology programming connecting industry, academia, STEM outreach, electronics, manufacturing, and emerging technology.",
        "Organized conferences, seminars, business tours, and technical programming."
    ], size=8.75)
    left_y = draw_section(c, "High-reliability foundation", left_x, left_y + 2, left_w)
    left_y = draw_para(c, "Collaborated with high-consequence customers and partners including DoD, CERN, Intel, and AMD; published industry articles, delivered technical talks, and participated in the HyperTransport Consortium.", left_x, left_y, left_w, size=8.9, leading=12, gap=8)

    right_y = draw_section(c, "Education", right_x, y, right_w)
    right_y = draw_para(c, "<b>University of Pittsburgh</b><br/>Bachelor of Science<br/>Academic grounding includes materials science, physical chemistry, and biology-related studies.", right_x, right_y, right_w, size=7.8, leading=10.4, gap=11)
    right_y = draw_section(c, "Credentials", right_x, right_y, right_w)
    right_y = draw_bullets(c, ["IBM Enterprise Design Thinking Practitioner", "Six Sigma Certification", "OSHA 10"], right_x, right_y, right_w, size=7.5, leading=9.7, gap=4)
    right_y = draw_section(c, "Honest boundary", right_x, right_y - 2, right_w)
    right_y = draw_para(c, "Verified evidence supports hands-on Python, agentic workflow patterns, retrieval, APIs, data workflows, and operating-system design. It does not support claiming production ownership of every preferred platform in the posting.", right_x, right_y, right_w, size=7.6, leading=10.2, gap=10)
    c.setFillColor(PURPLE)
    c.rect(right_x, right_y - 101, right_w, 101, fill=1, stroke=0)
    draw_para(c, "<b>Candidate vision</b><br/>russelldudek.github.io/K18/<br/><br/>Interactive thesis, AI Molecular Fit Contract, entry plan, and interview questions.", right_x + 10, right_y - 12, right_w - 20, size=7.2, leading=10, color=WHITE, gap=0)
    c.setFillColor(LAVENDER)
    c.rect(44, 55, 524, 118, fill=1, stroke=0)
    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 7.8)
    c.drawString(56, 157, "TRANSFERABLE BUILD PATTERNS")
    for x, heading, body in [
        (56, "Frame the opportunity", "Value, feasibility, data readiness, governance, adoption burden, reuse, and time-to-value."),
        (226, "Design the workflow", "Structured context, retrieval, AI agents, human judgment, escalation, decision records, and evaluation."),
        (396, "Operate for reliability", "Standard work, performance measures, root cause, accountability, and controlled handoffs.")
    ]:
        draw_para(c, f"<b>{heading}</b><br/>{body}", x, 141, 148, size=7.5, leading=10.2, gap=0)
    draw_footer(c, 2, 2)
    c.showPage()
    c.save()


def cover_letter_pdf():
    path = DOCS / "Russell-Dudek-K18-Cover-Letter.pdf"
    c = canvas.Canvas(str(path), pagesize=letter, pageCompression=1)
    configure(c, "Russell Dudek | K18 Cover Letter", "Cover letter for K18 AI Enablement & Solutions Lead")
    y = draw_header(c, "Russell Dudek", "Candidate for AI Enablement & Solutions Lead", 1, 1)
    y = draw_para(c, "<b>July 13, 2026</b><br/><br/>K18 Hiring Team<br/>AI Enablement &amp; Solutions Lead<br/>United States — Remote", 54, y, 504, size=8.5, leading=11, gap=12)
    y = draw_para(c, "Hiring Team,", 54, y, 504, size=9.4, leading=12.8, gap=8)
    paragraphs = [
        "K18's AI challenge is not a shortage of possible use cases. It is making the right ones fit the work well enough to survive contact with data, human judgment, production ownership, and everyday behavior. That is why the strongest phrase in your posting is not “AI-forward.” It is <b>embedded capabilities</b>.",
        "<b>My thesis:</b> AI earns the right to scale when business value, data readiness, human authority, production ownership, and adoption are bonded around a measurable workflow outcome.",
        "That is the work I do as an operator-technologist. At Vape-Jet, I lead AI-first operating transformation across production, purchasing, quality, customer success, support, engineering issue flow, ERP/Odoo, Jira, HubSpot, Slack, telemetry, and AI-assisted workflows. The point is not to add tools. It is to connect factory, field, customer, and machine-fleet signals into prioritized work, cleaner handoffs, earlier risk detection, standard work, training, and accountability.",
        "Through DudeWorth, I develop AI-readiness and opportunity frameworks spanning value, feasibility, data readiness, governance, adoption burden, reuse, and time-to-value. I also design agentic workflow patterns that make retrieval, human judgment, escalation, evaluation, and governance explicit. At Amazon, I learned what it takes for a mechanism to survive a 24/7 operation supporting approximately five million second-day orders annually. At Compunetics, I learned to translate among engineering, manufacturing, quality, and high-consequence customers without letting speed outrun process control.",
        "I also want to address the obvious concern. My verified evidence does not support pretending I have recent production ownership of every preferred platform or named agent framework in the posting. It does support Python, APIs and data workflows, TensorFlow concepts, RAG and agentic workflow patterns, human-in-the-loop design, and a long record of taking ambiguous technical work into operating reality. I would enter with an explicit platform ramp alongside K18's Data & Analytics and IT leaders—and welcome a bounded live build exercise as the fairest test.",
        "The independent candidate vision at <b>russelldudek.github.io/K18/</b> makes that approach inspectable through an interactive AI Molecular Fit Contract, a 90-day entry plan, and the questions I would use to discover K18's actual operating boundary. It is a hypothesis for discussion, not a claim about undisclosed K18 processes.",
        "I would value the opportunity to discuss how K18 can preserve its “keep it moving” culture while giving successful AI prototypes the ownership, evidence, and adoption path required to last.",
        "Carpe diem,<br/><b>Russell Dudek</b>"
    ]
    for i, text in enumerate(paragraphs):
        if i == 1:
            c.setFillColor(LAVENDER)
            p = Paragraph(text, para_style(size=8.8, leading=11.6, color=INK, font="Helvetica-Bold"))
            _, h = p.wrap(474, PAGE_H)
            c.rect(54, y - h - 16, 504, h + 16, fill=1, stroke=0)
            c.setFillColor(PURPLE)
            c.rect(54, y - h - 16, 5, h + 16, fill=1, stroke=0)
            p.drawOn(c, 68, y - h - 8)
            y -= h + 25
        else:
            y = draw_para(c, text, 54, y, 504, size=8.65 if i < 7 else 9, leading=11.8, gap=7)
    draw_footer(c, 1, 1)
    c.showPage()
    c.save()


def draw_report_page(c, title, subtitle, page_no, total):
    y = draw_header(c, title, subtitle, page_no, total, contact=False)
    c.setFont("Helvetica", 7.2)
    c.setFillColor(MUTED)
    c.drawString(44, 704, "Russell Dudek  |  Independent candidate vision  |  russelldudek.github.io/K18/")
    draw_rule(c, 44, 694, 524, PURPLE, 2)
    return 678


def draw_big_title(c, marker, title, deck, y=670):
    c.setFont("Courier-Bold", 7)
    c.setFillColor(PURPLE)
    c.drawString(44, y, marker.upper())
    y -= 44
    y = draw_para(c, title, 44, y, 524, size=30, leading=29, font="Helvetica-Bold", gap=13)
    y = draw_para(c, deck, 44, y, 500, size=11, leading=15, color=MUTED, gap=18)
    return y


def draw_card(c, x, y, width, height, title, text, fill=WHITE, accent=PURPLE, size=8.1):
    c.setFillColor(fill)
    c.setStrokeColor(LINE)
    c.setLineWidth(.7)
    c.rect(x, y - height, width, height, fill=1, stroke=1)
    c.setFillColor(accent)
    c.rect(x, y - 4, width, 4, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x + 12, y - 22, title)
    draw_para(c, text, x + 12, y - 34, width - 24, size=size, leading=size * 1.33, gap=0)


def interview_brief_pdf():
    path = DOCS / "Russell-Dudek-K18-Interview-Brief.pdf"
    c = canvas.Canvas(str(path), pagesize=letter, pageCompression=1)
    configure(c, "Russell Dudek | K18 Interview Thesis Brief", "Four-page interview thesis brief for K18 AI Enablement & Solutions Lead")

    y = draw_report_page(c, "AI Enablement & Solutions Lead", "Interview thesis brief", 1, 4)
    y = draw_big_title(c, "01 / Executive argument", "make AI click into the work.", "K18 is not hiring an AI strategist who stays at the whiteboard. It is hiring a builder who can convert cross-functional demand into useful prototypes, then make the winners reliable, adopted, measurable, and governable.", y)
    card_w, card_h = 252, 118
    draw_card(c, 44, y, card_w, card_h, "Actual mandate", "Turn decentralized demand across marketing, eCommerce, creative, operations, and finance into a governed portfolio of embedded workflows with accountable owners and production handoffs.")
    draw_card(c, 316, y, card_w, card_h, "Company moment", "Biology-first science, professional-channel credibility, social/eCommerce strength, and strong double-digit growth inside Unilever Prestige Beauty.")
    y -= card_h + 16
    draw_card(c, 44, y, card_w, card_h, "Candidate thesis", "AI earns the right to scale when it matches the real structure of work: value, data readiness, human authority, production ownership, and adoption.", LAVENDER)
    draw_card(c, 316, y, card_w, card_h, "White-space contribution", "Treat every use case as an operating-fit contract so the smallest next action, stop condition, authority boundary, and production path are visible.", LAVENDER)
    y -= card_h + 22
    draw_para(c, "<b>Company evidence:</b> official K18 role, careers and science pages; Unilever acquisition, performance, and leadership communications. Illustrative workflow ideas remain hypotheses for discovery.", 44, y, 524, size=7.6, leading=10, color=MUTED, gap=0)
    draw_footer(c, 1, 4)
    c.showPage()

    y = draw_report_page(c, "AI Molecular Fit Contract", "Operating model", 2, 4)
    y = draw_big_title(c, "02 / Five concurrent bonds", "the workflow is the structure.", "A use case enters production only when the work around the model is explicit enough to sustain value, trust, ownership, and behavior.", y)
    data = [
        ["Bond", "Core question", "Evidence before scale"],
        ["Business value", "What measurable work outcome changes?", "Baseline, consequence, target, stop condition"],
        ["Data readiness", "Is context trusted, accessible, and permitted?", "Quality, permission, lineage, retrieval boundary"],
        ["Human authority", "Who decides, reviews, overrides, or stops?", "Approval, exception, escalation, and review rules"],
        ["Production ownership", "Who sustains integration and reliability?", "Architecture, deployment, monitoring, support"],
        ["Adoption path", "What behavior changes in real work?", "Champion, training, documentation, retained use"],
    ]
    table = Table(data, colWidths=[100, 190, 234], rowHeights=[24, 42, 42, 42, 42, 42])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), PURPLE), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, 0), 7.5),
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"), ("TEXTCOLOR", (0, 1), (0, -1), PURPLE),
        ("FONTNAME", (1, 1), (-1, -1), "Helvetica"), ("FONTSIZE", (0, 1), (-1, -1), 7.2),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("GRID", (0, 0), (-1, -1), .5, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]))
    table.wrapOn(c, 524, 300)
    table.drawOn(c, 44, y - 234)
    y -= 254
    modes = [
        ("Discover", "Problem, baseline, or owner unclear. Output: bounded workflow and next evidence."),
        ("Prototype", "Value and data credible; ownership or adoption incomplete. Output: smallest useful proof."),
        ("Embed", "All five bonds explicit. Output: production partnership, telemetry, and change control."),
        ("Hold", "Authority, privacy, permission, or ownership missing. Output: named blocker and escalation.")
    ]
    for i, (title, text) in enumerate(modes):
        x = 44 + (i % 2) * 272
        top = y - (i // 2) * 92
        draw_card(c, x, top, 252, 76, title, text, fill=SURFACE, size=7.3)
    y -= 188
    draw_para(c, "<b>Decision-rights hypothesis:</b> The lead qualifies opportunities and builds bounded proofs; functional owners own outcomes and behavior; Data Science & Analytics owns platform/data integrity; IT owns production reliability and integration; VP partners resolve standards and portfolio tradeoffs. The precise K18/Unilever boundary must be discovered.", 44, y, 524, size=7.6, leading=10, gap=0)
    draw_footer(c, 2, 4, "Candidate hypothesis for discussion; not a description of K18's current process.")
    c.showPage()

    y = draw_report_page(c, "Evidence & objection", "Transferability", 3, 4)
    y = draw_big_title(c, "03 / Proof without inflation", "show the adjacent evidence.", "The fit is a career pattern of mechanism building—not a claim to every preferred platform or a synthetic model-engineering biography.", y)
    evidence = [
        ("Vape-Jet / current", "AI-first operating transformation across factory, field, customer, machine-fleet, ERP, issue-flow, telemetry, and collaboration systems."),
        ("DudeWorth / AI framing", "Value, feasibility, data, governance, adoption, reuse, and time-to-value frameworks; agentic patterns with retrieval, human judgment, escalation, and evaluation."),
        ("Amazon / scale", "24/7 launch and execution supporting approximately five million second-day orders annually; visibility, standard work, and escalation."),
        ("Compunetics / consequence", "Engineering, manufacturing, quality, delivery, and technical programs in advanced electronics and high-reliability environments.")
    ]
    for i, (title, text) in enumerate(evidence):
        x = 44 + (i % 2) * 272
        top = y - (i // 2) * 108
        draw_card(c, x, top, 252, 92, title, text, fill=WHITE, size=7.6)
    y -= 232
    c.setFillColor(PURPLE)
    c.rect(44, y - 124, 524, 124, fill=1, stroke=0)
    draw_para(c, "<b>Strongest objection</b><br/><br/>“Where is the verified recent production ownership of Databricks, Azure AI, or the named agent frameworks?”<br/><br/>The evidence supports Python, APIs and data workflows, TensorFlow concepts, RAG and agentic workflow patterns, human-in-the-loop design, and operating-system work. It does not support claiming every preferred platform.", 60, y - 16, 492, size=8.2, leading=10.8, color=WHITE, gap=0)
    y -= 144
    draw_card(c, 44, y, 524, 88, "Fair technical case", "Provide one representative workflow, a small allowed dataset, an explicit risk boundary, and 90 minutes. Evaluate problem framing, prototype choice, source handling, evaluation, human authority, production handoff, and restraint—not tool-name recitation.", fill=LAVENDER, size=8)
    draw_footer(c, 3, 4, "All candidate claims are limited to verified evidence and stated claim strength.")
    c.showPage()

    y = draw_report_page(c, "Entry & discovery agenda", "First conversations", 4, 4)
    y = draw_big_title(c, "04 / First 90 days", "listen broadly. build narrowly.", "Create business value and an operating system at the same time: visible demand, bounded proofs, named owners, explicit authority, and evidence-backed production handoffs.", y)
    phases = [
        ("Days 01–30", "Align decision rights; inventory active tools and demand; baseline workflows; define privacy, authority, and production boundaries."),
        ("Days 31–60", "Ship two or three bounded proofs; instrument use, quality, overrides, and cost; publish the first playbook and training path."),
        ("Days 61–90", "Move winners into production partnership; establish portfolio cadence; harvest reusable components; show what stopped and why.")
    ]
    for i, (title, text) in enumerate(phases):
        draw_card(c, 44, y - i * 90, 524, 76, title, text, fill=LAVENDER if i == 1 else WHITE, size=8)
    y -= 286
    c.setFillColor(BLACK)
    c.rect(44, y - 196, 524, 196, fill=1, stroke=0)
    y2 = draw_para(c, "<b>Executive questions</b>", 60, y - 18, 492, size=13, leading=15, color=WHITE, gap=10)
    questions = [
        "Which pilots have crossed into retained weekly use?",
        "Where do AI efforts stall today?",
        "How are K18 and Unilever decision rights divided?",
        "Which judgments must remain unmistakably human?",
        "What would embedded AI look like after six months?"
    ]
    for i, q in enumerate(questions, 1):
        y2 = draw_para(c, f"<font color='#BBB4F2'>0{i}</font> &nbsp; {q}", 60, y2, 492, size=8.2, leading=10.7, color=WHITE, gap=4)
    y -= 214
    draw_para(c, "<b>Sources:</b> official K18 job, careers, science, and website pages; Unilever acquisition announcement, 2025 performance release, and December 2025 CEO fireside chat. Full public URLs and fact boundaries are documented in sources.md.", 44, y, 524, size=7.2, leading=9.5, color=MUTED, gap=0)
    draw_footer(c, 4, 4)
    c.showPage()
    c.save()


def plan_pdf():
    path = DOCS / "Russell-Dudek-K18-90-Day-Plan.pdf"
    c = canvas.Canvas(str(path), pagesize=letter, pageCompression=1)
    configure(c, "Russell Dudek | K18 90-Day Entry Plan", "Two-page candidate entry plan for K18 AI Enablement & Solutions Lead")

    y = draw_report_page(c, "90-day entry plan", "Learn and prove", 1, 2)
    y = draw_big_title(c, "Page 01 / Days 01–60", "earn the right to build.", "The first quarter should create value and an operating system at the same time. Actual sequencing must follow K18's active portfolio, architecture, and decision rights.", y)
    phases = [
        ("Days 01–15 / align", ["Confirm mandate, decision rights, budget, and capacity with VP sponsors.", "Meet functional and workflow owners across the public role scope.", "Map active AI tools, prototypes, vendors, data, and production paths.", "Agree immediate privacy, claim, brand, financial, and people-risk red lines."]),
        ("Days 16–30 / qualify", ["Observe selected workflows and establish baseline friction and consequence.", "Apply the five-bond fit contract to the first opportunity portfolio.", "Name business owner, technical owner, authority, measure, and stop condition.", "Publish a lightweight intake and decision record teams will use."])
    ]
    for i, (title, items) in enumerate(phases):
        x = 44 + i * 272
        c.setFillColor(SURFACE if i == 0 else LAVENDER)
        c.rect(x, y - 178, 252, 178, fill=1, stroke=0)
        c.setFillColor(PURPLE)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(x + 14, y - 24, title)
        draw_bullets(c, items, x + 14, y - 44, 224, size=7.5, leading=10, gap=5)
    y -= 198
    draw_card(c, 44, y, 524, 82, "First-month outputs", "Opportunity map · Decision-rights map · Task-specific evaluation starter · Two proof charters with smallest useful outcome, allowed data, authority boundary, owner, instrumentation, and stop condition.", fill=WHITE, size=8)
    y -= 102
    phases2 = [
        ("Days 31–45 / build", "Prototype two or three selected workflows with representative data and explicit human review. Choose the simplest intervention—enable, assist, automate, agent, or deterministic integration—and instrument sources, failures, overrides, latency, and feedback."),
        ("Days 46–60 / test in work", "Run controlled field use with workflow owners and a small champion group. Compare to baseline, document new work created, and decide embed, iterate, hold, or retire with accountable owners.")
    ]
    for i, (title, text) in enumerate(phases2):
        draw_card(c, 44 + i * 272, y, 252, 122, title, text, fill=LAVENDER if i == 0 else WHITE, size=7.7)
    draw_footer(c, 1, 2, "Operating rule: no orphan proofs and no production promise without a sustaining owner.")
    c.showPage()

    y = draw_report_page(c, "90-day entry plan", "Embed and compound", 2, 2)
    y = draw_big_title(c, "Page 02 / Days 61–90", "make the winners durable.", "Production handoff is not a final meeting. It is a bonded ownership system for architecture, data, monitoring, support, human authority, training, and change.", y)
    phases = [
        ("Days 61–75 / production", ["Move only evidence-backed proofs into Data & Analytics and IT planning.", "Finalize interfaces, permissions, deployment, monitoring, support, and rollback.", "Define review queues, escalation, audit evidence, and change triggers.", "Translate the solution into workflow-specific training and documentation."]),
        ("Days 76–90 / portfolio", ["Launch a monthly review across value, adoption, trust, cost, ownership, and capacity.", "Publish reusable components, evaluations, and decision records.", "Show what stopped and why; stopping weak work is a portfolio success.", "Present a next-quarter roadmap with explicit tradeoffs and dependencies."])
    ]
    for i, (title, items) in enumerate(phases):
        x = 44 + i * 272
        c.setFillColor(LAVENDER if i == 0 else SURFACE)
        c.rect(x, y - 174, 252, 174, fill=1, stroke=0)
        c.setFillColor(PURPLE)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(x + 14, y - 24, title)
        draw_bullets(c, items, x + 14, y - 44, 224, size=7.4, leading=9.8, gap=5)
    y -= 194
    data = [
        ["Cadence", "Purpose", "Decision"],
        ["Weekly proof review", "Evidence, failure, blocker, next smallest test", "Continue / adjust / hold"],
        ["Biweekly handoff", "Architecture, data, security, monitoring, support", "Accept / return with gap"],
        ["Monthly portfolio", "Value, adoption, risk, capacity, reuse", "Fund / scale / pause / retire"],
        ["Quarterly harvest", "Components, evaluations, playbooks, training", "Standardize / localize"]
    ]
    table = Table(data, colWidths=[120, 270, 134], rowHeights=[23, 34, 34, 34, 34])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLACK), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.2), ("GRID", (0, 0), (-1, -1), .5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 7)
    ]))
    table.wrapOn(c, 524, 200)
    table.drawOn(c, 44, y - 159)
    y -= 180
    draw_card(c, 44, y, 252, 106, "Day-90 scorecard", "Qualified opportunities · Time to proof · Retained use · Quality and override signals · Production conversions · Stopped work with explicit reasons", fill=LAVENDER, size=7.6)
    draw_card(c, 316, y, 252, 106, "Exit conditions", "Visible portfolio · Named owners · At least one embedded or production-ready workflow, subject to discovery · Reusable evaluation pattern · Transparent next-quarter capacity tradeoff", fill=WHITE, size=7.6)
    draw_footer(c, 2, 2)
    c.showPage()
    c.save()


def canvas_pdf():
    path = DOCS / "Russell-Dudek-K18-AI-Molecular-Fit-Canvas.pdf"
    c = canvas.Canvas(str(path), pagesize=letter, pageCompression=1)
    configure(c, "Russell Dudek | K18 AI Molecular Fit Canvas", "One-page interview working sheet for framing an AI use case")
    y = draw_header(c, "AI Molecular Fit Canvas", "Interview working sheet", 1, 1, contact=False)
    c.setFont("Helvetica", 7.2)
    c.setFillColor(MUTED)
    c.drawString(44, 704, "Russell Dudek  |  Candidate for AI Enablement & Solutions Lead  |  russelldudek.github.io/K18/")
    draw_rule(c, 44, 694, 524, PURPLE, 2)
    y = draw_para(c, "Frame one real workflow before choosing a model, agent, or platform. Expose the five operating bonds, choose the smallest useful intervention, and make the stop condition visible.", 44, 674, 524, size=9, leading=12, color=MUTED, gap=8)
    c.setFillColor(LAVENDER)
    c.rect(44, y - 42, 524, 42, fill=1, stroke=0)
    draw_para(c, "<b>Hypothesis worksheet:</b> Complete with K18 stakeholders. Blank fields intentionally avoid assumptions about current tools, data, workflows, or governance.", 56, y - 10, 500, size=7.7, leading=10, gap=0)
    y -= 56
    boxes = [
        ("1 / Workflow & friction", "Whose work? Which trigger, decision, handoff, delay, exception, or repeat effort?"),
        ("2 / Business value", "What measurable outcome changes? Baseline and consequence of doing nothing?"),
        ("3 / Data readiness", "Sources, permissions, lineage, quality, and trusted retrieval boundary?"),
        ("4 / Human authority", "Who decides, reviews, overrides, escalates, or stops? What must AI never do?"),
        ("5 / Production ownership", "Who owns architecture, deployment, monitoring, support, change, and rollback?"),
        ("6 / Adoption path", "What behavior changes? Champion, training, documentation, retained-use signal?"),
        ("7 / Smallest useful proof", "Enable, assist, automate, agent, or deterministic integration? Representative test?"),
        ("8 / Decision & stop condition", "Discover, Prototype, Embed, or Hold? Which evidence changes the decision?")
    ]
    box_w, box_h = 252, 112
    for i, (title, prompt) in enumerate(boxes):
        x = 44 + (i % 2) * 272
        top = y - (i // 2) * 124
        c.setFillColor(WHITE if i % 3 else SURFACE)
        c.setStrokeColor(LINE)
        c.rect(x, top - box_h, box_w, box_h, fill=1, stroke=1)
        c.setFillColor(PURPLE)
        c.setFont("Helvetica-Bold", 7.8)
        c.drawString(x + 10, top - 17, title.upper())
        draw_para(c, prompt, x + 10, top - 29, box_w - 20, size=6.8, leading=8.6, color=MUTED, gap=0)
        for offset in (68, 85, 102):
            draw_rule(c, x + 10, top - offset, box_w - 20, LINE, .5)
    y -= 4 * 124 + 8
    data = [["Value", "Data", "Authority", "Ownership", "Adoption", "Operating mode"], ["1 2 3 4 5", "1 2 3 4 5", "1 2 3 4 5", "1 2 3 4 5", "1 2 3 4 5", "Discover / Prototype / Embed / Hold"]]
    table = Table(data, colWidths=[62, 62, 70, 76, 66, 188], rowHeights=[20, 27])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), PURPLE), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 6.5),
        ("GRID", (0, 0), (-1, -1), .5, LINE), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))
    table.wrapOn(c, 524, 60)
    table.drawOn(c, 44, y - 47)
    draw_footer(c, 1, 1)
    c.showPage()
    c.save()


def main():
    DOCS.mkdir(parents=True, exist_ok=True)
    resume_pdf()
    cover_letter_pdf()
    interview_brief_pdf()
    plan_pdf()
    canvas_pdf()
    print("Built 5 branded PDF artifacts")


if __name__ == "__main__":
    main()
