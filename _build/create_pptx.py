#!/usr/bin/env python3
"""Generate the Cortex Code Enablement PPTX for LEAP Denmark."""

import os
from pptx import Presentation
from pptx.util import Pt
from pptx.oxml.ns import qn
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.text import PP_ALIGN

# --- Paths ---
BASE_DECK = os.path.expanduser(
    "~/.snowflake/cortex/skills/enablement-package/templates/base-deck.pptx"
)
OUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_FILE = os.path.join(OUT_DIR, "Cortex_Code_Enablement_LEAP_DK.pptx")

# --- Config ---
PARTNER = "LEAP"
COUNTRY = "Denmark"
LAB_TITLE = "Financial Services Hands-On Lab"
LAB_DATE = "April 2026"
PRESENTER_NAME = "TBD"
PRESENTER_TITLE = "TBD"
PRESENTER_COUNT = 1

EXERCISES = [
    ("Exercise 1: Getting Started", "Environment setup, demo database generation, and data exploration"),
    ("Exercise 2: Semantic Views", "Build self-service analytics with Cortex Analyst"),
    ("Exercise 3: Cortex Agents", "AI-assisted regulatory reporting with Snowflake Intelligence"),
    ("Exercise 4: Dynamic Tables & Streamlit", "Real-time pipelines and interactive dashboards"),
]


# ---------- helpers ----------

def _suppress_bullet(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    for tag in ('a:buChar', 'a:buAutoNum', 'a:buBlip', 'a:buFont', 'a:buSzPct', 'a:buSzPts'):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    pPr.append(pPr.makeelement(qn('a:buNone'), {}))


def populate_body(placeholder, lines):
    tf = placeholder.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, (text, is_header) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if not text:
            p.space_after = Pt(4)
            continue
        run = p.add_run()
        run.text = text
        if is_header:
            run.font.size = Pt(12)
            run.font.bold = True
            p.space_before = Pt(10) if i > 0 else Pt(0)
            p.space_after = Pt(2)
            _suppress_bullet(p)
        else:
            run.font.size = Pt(10)
            run.font.bold = False
            p.space_before = Pt(0)
            p.space_after = Pt(2)


def _set_presenter(text_frame, name, title):
    tf = text_frame
    tf.clear()
    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    r0 = p0.add_run()
    r0.text = name
    r0.font.size = Pt(11)
    r0.font.bold = True
    r0.font.color.theme_color = MSO_THEME_COLOR.LIGHT_1
    p1 = tf.add_paragraph()
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = title
    r1.font.size = Pt(11)
    r1.font.color.theme_color = MSO_THEME_COLOR.LIGHT_1


# ---------- main ----------

def main():
    prs = Presentation(BASE_DECK)

    # ---- Slide 1: Cover ----
    slide1 = prs.slides[0]
    for ph in slide1.placeholders:
        idx = ph.placeholder_format.idx
        if idx == 0:
            paras = list(ph.text_frame.paragraphs)
            if len(paras) >= 2:
                for run in paras[1].runs:
                    run.text = ""
                if paras[1].runs:
                    paras[1].runs[0].text = LAB_TITLE
        elif idx == 3:
            for run in ph.text_frame.paragraphs[0].runs:
                run.text = ""
            if ph.text_frame.paragraphs[0].runs:
                ph.text_frame.paragraphs[0].runs[0].text = LAB_DATE

    # ---- Slide 3: Speakers & Agenda ----
    slide3 = prs.slides[2]

    # 1-presenter mode: set top text, clear bottom text, hide bottom photo
    for shape in slide3.shapes:
        if not shape.has_text_frame:
            continue
        raw = shape.text_frame.text
        if "Jonathan" in raw:
            _set_presenter(shape.text_frame, PRESENTER_NAME, PRESENTER_TITLE)
        if "Bhaskar" in raw:
            shape.text_frame.clear()

    # Hide bottom photo off-canvas
    for shape in slide3.shapes:
        if shape.shape_type == 13:  # PICTURE
            top_inches = shape.top / 914400
            if 3.0 < top_inches < 3.6:
                shape.left = int(20 * 914400)
                break

    # Update agenda items
    for shape in slide3.shapes:
        if not shape.has_text_frame:
            continue
        raw = shape.text_frame.text.strip()
        if raw == "Partner Activation Journey":
            tf = shape.text_frame
            tf.clear()
            r = tf.paragraphs[0].add_run()
            r.text = "Hands-On Lab"
            r.font.size = Pt(10)
            r.font.bold = True
        if raw.startswith("Call to"):
            tf = shape.text_frame
            tf.clear()
            r = tf.paragraphs[0].add_run()
            r.text = "Q&A &"
            r.font.size = Pt(10)
            r.font.bold = True
            p2 = tf.add_paragraph()
            r2 = p2.add_run()
            r2.text = "Next Steps"
            r2.font.size = Pt(10)
            r2.font.bold = True

    # ---- Slide 11: Lab Access (non-Accenture partner) ----
    slide11 = prs.slides[10]
    for shape in slide11.shapes:
        if not shape.has_text_frame:
            continue
        full_text = shape.text_frame.text
        # Replace Accenture-specific lab access content
        if "accenture" in full_text.lower() or "enterprise_id" in full_text.lower() or "Sameer" in full_text:
            tf = shape.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            lines = [
                ("Lab Account URL:", True),
                ("[Will be provided before the session]", False),
                ("", False),
                ("Username:", True),
                ("[Your assigned username]", False),
                ("", False),
                ("Password:", True),
                ("[Will be shared securely before the session]", False),
                ("", False),
                ("Questions? Contact your LEAP session organizer.", False),
            ]
            for i, (text, bold) in enumerate(lines):
                if i == 0:
                    para = p
                else:
                    para = tf.add_paragraph()
                if not text:
                    para.space_after = Pt(2)
                    continue
                run = para.add_run()
                run.text = text
                run.font.size = Pt(10)
                run.font.bold = bold
                run.font.color.theme_color = MSO_THEME_COLOR.LIGHT_1

    # ---- Add new slides ----
    LAYOUT_TWO_COL = prs.slide_layouts[6]

    # Scenario slide
    scenario = prs.slides.add_slide(LAYOUT_TWO_COL)
    scenario.placeholders[0].text = "Your Customer: NordKredit Bank"
    sp = scenario.placeholders[3]._element
    sp.getparent().remove(sp)

    populate_body(scenario.placeholders[1], [
        ("About NordKredit", True),
        ("Mid-size Danish bank headquartered in Copenhagen", False),
        ("Revenue: DKK 4.2B | Employees: 2,800", False),
        ("Operations across Copenhagen, Aarhus, Odense, Aalborg", False),
        ("", False),
        ("Current Challenges", True),
        ("Legacy Oracle DW — expensive, can't scale", False),
        ("Manual ETL pipelines break nightly", False),
        ("Compliance reporting takes 3 weeks per quarter", False),
        ("Branch managers use 2-week-old Excel reports", False),
    ])

    populate_body(scenario.placeholders[2], [
        ("What They Need", True),
        ("Self-service analytics for business users", False),
        ("AI-assisted regulatory reporting", False),
        ("Real-time dashboards for branch managers", False),
        ("", False),
        ("Regulatory Context", True),
        ("GDPR, EU DORA, PSD2, MiFID II", False),
        ("Danish FSA (Finanstilsynet) oversight", False),
        ("", False),
        ("Urgency", True),
        ("Board presentation Q3 2026 on Digital Transformation", False),
        ("DKK 15-25M budget approved", False),
    ])

    # Exercise overview slides
    for ex_title, ex_desc in EXERCISES:
        slide = prs.slides.add_slide(LAYOUT_TWO_COL)
        slide.placeholders[0].text = ex_title
        sp = slide.placeholders[3]._element
        sp.getparent().remove(sp)

        if "Getting Started" in ex_title:
            populate_body(slide.placeholders[1], [
                ("What You'll Do", True),
                ("Upload lab files to Snowsight workspace", False),
                ("Open Cortex Code and verify your environment", False),
                ("Generate NordKredit Bank's demo database", False),
                ("Explore the data with business questions", False),
            ])
            populate_body(slide.placeholders[2], [
                ("Demo Database", True),
                ("NORDKREDIT_DEMO", False),
                ("", False),
                ("Schemas: RAW, ANALYTICS, GOVERNANCE", False),
                ("", False),
                ("Tables", True),
                ("CUSTOMERS (500 rows, Danish names & CPR)", False),
                ("ACCOUNTS (800 accounts in DKK)", False),
                ("TRANSACTIONS (5,000 transactions)", False),
                ("LOANS (300 loans with NPL status)", False),
                ("AML_ALERTS (50 suspicious activity alerts)", False),
            ])

        elif "Semantic" in ex_title:
            populate_body(slide.placeholders[1], [
                ("What You'll Do", True),
                ("Create a semantic view over banking data", False),
                ("Add Danish banking synonyms (indlån, udlån)", False),
                ("Test with natural language questions", False),
                ("Iterate and improve the model", False),
            ])
            populate_body(slide.placeholders[2], [
                ("Before", True),
                ("Business users wait days for SQL team", False),
                ("Ad-hoc requests create IT bottleneck", False),
                ("", False),
                ("After", True),
                ("Ask questions in plain language", False),
                ("Get answers in seconds, not days", False),
                ("Self-service analytics for all teams", False),
            ])

        elif "Cortex Agents" in ex_title:
            populate_body(slide.placeholders[1], [
                ("What You'll Do", True),
                ("Create an AI agent for compliance & analytics", False),
                ("Ask complex regulatory questions", False),
                ("Generate board-ready reports automatically", False),
            ])
            populate_body(slide.placeholders[2], [
                ("Before", True),
                ("Quarterly reporting takes 3 weeks", False),
                ("Cross-referencing requires manual work", False),
                ("", False),
                ("After", True),
                ("Regulatory data gathered in seconds", False),
                ("Board report drafted in minutes", False),
                ("Real-time compliance self-service", False),
            ])

        elif "Dynamic" in ex_title:
            populate_body(slide.placeholders[1], [
                ("What You'll Do", True),
                ("Create staging & mart Dynamic Tables", False),
                ("Build a Streamlit dashboard for branch managers", False),
                ("Demo real-time pipeline with live inserts", False),
            ])
            populate_body(slide.placeholders[2], [
                ("Before", True),
                ("Manual ETL breaks overnight", False),
                ("Excel reports are 2 weeks stale", False),
                ("", False),
                ("After", True),
                ("Declarative pipelines refresh in minutes", False),
                ("Interactive dashboards with live data", False),
                ("No ETL code to maintain", False),
            ])

    # Key Takeaways slide
    takeaways = prs.slides.add_slide(LAYOUT_TWO_COL)
    takeaways.placeholders[0].text = "Key Takeaways"
    sp = takeaways.placeholders[3]._element
    sp.getparent().remove(sp)

    populate_body(takeaways.placeholders[1], [
        ("What We Built Today", True),
        ("Semantic View — self-service analytics in plain language", False),
        ("Cortex Agent — AI-assisted regulatory reporting", False),
        ("Dynamic Tables — real-time data pipelines, no ETL code", False),
        ("Streamlit Dashboard — interactive branch performance view", False),
    ])

    populate_body(takeaways.placeholders[2], [
        ("Impact for NordKredit", True),
        ("Ad-hoc queries: days → seconds", False),
        ("Regulatory reporting: 3 weeks → minutes", False),
        ("Dashboard freshness: 2 weeks → 5 minutes", False),
        ("", False),
        ("Next Steps", True),
        ("Try with your own customer's data", False),
        ("Schedule a deeper workshop", False),
        ("Explore the 26 bundled Cortex Code skills", False),
    ])

    # ---- Reorder Q&A and Thank You to end ----
    xml_slides = prs.slides._sldIdLst
    qa_el = xml_slides[11]
    ty_el = xml_slides[12]
    xml_slides.remove(qa_el)
    xml_slides.remove(ty_el)
    xml_slides.append(qa_el)
    xml_slides.append(ty_el)

    # ---- Speaker Notes ----
    total_slides = len(prs.slides)
    SPEAKER_NOTES = {
        0: "Welcome everyone. I'm [presenter name] from LEAP. Today we have a hands-on session where you'll experience Cortex Code — Snowflake's AI coding agent — building real solutions for a fictional Danish bank. Everyone will be building something today, not just watching.",
        1: "Please take a moment to read the Safe Harbor statement. This is required for compliance.",
        2: "Quick agenda walkthrough: We'll start with an overview of Cortex Code — what it is, how it works, and why it matters for partners. Then we'll jump into the hands-on lab where you'll build analytics pipelines and dashboards for NordKredit Bank. We'll wrap up with Q&A and next steps.",
        3: "Pain point slide: Existing coding assistants like Copilot or ChatGPT don't understand your data warehouse. They're designed for application development, not data teams. They can't see your schemas, don't know your catalog, and can generate SQL that looks right but is wrong.",
        4: "This is what makes Cortex Code different. Four pillars: Intelligence (built on frontier LLMs), Relevance (understands your Snowflake catalog and metadata), Integration (works inside Snowsight and from CLI), Governance (respects RBAC — data never leaves Snowflake). The governance point is critical for FSI customers like NordKredit.",
        5: "Skills are pre-built expert playbooks. There are 26 bundled skills covering AI/ML, data engineering, governance, app development, and more. Key insight for partners: you can also create your OWN proprietary skills. This is a major differentiator — you can encode your domain expertise and methodologies into reusable skills.",
        6: "Read one or two partner quotes. Highlight concrete numbers: 80% migration automation, 500 hours saved in 20 days. Ask the audience: what would this kind of acceleration mean for your projects?",
        7: "Three personas. Ask the audience which resonates most for their role. Sales Leaders care about faster POCs. Delivery Leaders care about 30-50% faster project delivery. Technical COEs care about fewer production issues and better code quality.",
        8: "Two ways to access Cortex Code: Snowsight (browser) and CLI (terminal). Today we'll use Snowsight since everyone has a browser. CLI is ideal for developers who want to work from their IDE or terminal, with access to local files and git.",
        9: "Transition slide. Let's move from slides to building. The next 90 minutes are hands-on — you'll be pasting prompts and watching Cortex Code generate real SQL, pipelines, and dashboards.",
        10: "Critical moment: make sure EVERYONE has access before proceeding. Walk around the room or check chat. Common issues: wrong role, browser cache, VPN. Don't rush this step.",
        # New slides (scenario + exercises + takeaways) start at index 13 after base deck
        13: "Introduce the customer scenario. NordKredit is a fictional Danish bank — but the challenges are real. Walk through the pain points and ask if anyone recognizes these from their own clients.",
        14: "Exercise 1: Getting Started. This is the foundation. Everyone will generate the demo database. Remind people: they're pasting prompts, not writing code. Walk them through the first prompt step by step.",
        15: "Exercise 2: Semantic Views. This addresses the Head of Data's pain point — business users waiting days for SQL answers. After this exercise, anyone can query data in plain language.",
        16: "Exercise 3: Cortex Agents. This is the wow moment — an AI agent that can draft regulatory reports in minutes instead of weeks. Show the before/after metrics. This is what gets compliance teams excited.",
        17: "Exercise 4: Dynamic Tables and Streamlit. The grand finale — real-time pipelines and interactive dashboards. Insert live data and watch it flow through the pipeline. This is the 'aha' moment for most attendees.",
        18: "Recap what was built. Hit the key metrics: days to seconds, weeks to minutes. Ask: which of these capabilities would make the biggest impact for your current projects?",
        # Q&A and Thank You are now at the end
        total_slides - 2: "Open Q&A. If time permits, offer a bonus demo: ask attendees to suggest something for Cortex Code to build. Common requests: 'can it write a stored procedure?' 'can it create a masking policy?' — CoCo can do both.",
        total_slides - 1: "Thank everyone for their time. Next steps: reuse this lab with real customer data, schedule a deeper workshop with your team, provide feedback on what worked and what to improve. Share your contact info.",
    }

    for slide_idx, notes_text in SPEAKER_NOTES.items():
        if slide_idx < len(prs.slides):
            slide = prs.slides[slide_idx]
            tf = slide.notes_slide.notes_text_frame
            tf.clear()
            tf.paragraphs[0].text = notes_text

    # ---- Save ----
    prs.save(OUT_FILE)
    print(f"Saved: {OUT_FILE}")
    print(f"Total slides: {len(prs.slides)}")

    # ---- Post-build review ----
    import unicodedata

    def visual_width(text):
        w = 0
        for ch in text:
            w += 2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1
        return w

    print("\n--- Post-Build Review ---")

    # Slide count check
    expected = 13 + 1 + len(EXERCISES) + 1  # base + scenario + exercises + takeaways
    print(f"Slide count: {len(prs.slides)} (expected {expected})")

    # Presenter text check
    slide3 = prs.slides[2]
    for shape in slide3.shapes:
        if shape.has_text_frame:
            paras = list(shape.text_frame.paragraphs)
            text = shape.text_frame.text
            if PRESENTER_NAME in text:
                para_count = len([p for p in paras if p.text.strip()])
                print(f"Presenter text box: {para_count} lines ({'OK' if para_count == 2 else 'WARN'})")

    # Presenter photo check
    for shape in slide3.shapes:
        if shape.shape_type == 13:
            top_in = shape.top / 914400
            left_in = shape.left / 914400
            if 1.4 < top_in < 1.7:
                print(f"Top photo: T={top_in:.2f}\", L={left_in:.2f}\" (OK)")
            if 3.0 < top_in < 3.6:
                status = "off-canvas" if left_in > 10 else "VISIBLE"
                print(f"Bottom photo: T={top_in:.2f}\", L={left_in:.2f}\" ({status})")

    # Text overflow scan
    overflow_count = 0
    for slide_idx, slide in enumerate(prs.slides):
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    full_text = para.text
                    if not full_text.strip():
                        continue
                    shape_width_in = shape.width / 914400
                    if visual_width(full_text) > 80 and shape_width_in < 4:
                        overflow_count += 1
                        if overflow_count <= 5:
                            print(f"Possible overflow: Slide {slide_idx + 1}, shape {shape.shape_id}: '{full_text[:50]}...'")

    if overflow_count == 0:
        print("Text overflow check: PASS (no issues)")
    else:
        print(f"Text overflow check: {overflow_count} potential overflow(s)")

    print("\nPost-build review complete.")


if __name__ == "__main__":
    main()
