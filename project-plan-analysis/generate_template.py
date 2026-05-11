import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

wb = openpyxl.Workbook()

# ── colour palette ────────────────────────────────────────────────────────────
DARK_BLUE   = "1F3864"
MID_BLUE    = "2E5FA3"
LIGHT_BLUE  = "BDD7EE"
SECTION_BG  = "D6E4F0"
ALT_ROW     = "EBF3FB"
WHITE       = "FFFFFF"
GRAY        = "F2F2F2"
GREEN       = "E2EFDA"
YELLOW      = "FFF2CC"
RED_LIGHT   = "FCE4D6"
ORANGE      = "FDEBD0"

def hfill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def hfont(bold=False, color="000000", size=10, italic=False):
    return Font(bold=bold, color=color, size=size, italic=italic, name="Calibri")

def center():
    return Alignment(horizontal="center", vertical="center", wrap_text=True)

def left():
    return Alignment(horizontal="left", vertical="center", wrap_text=True)

thin = Side(style="thin", color="BFBFBF")
thick = Side(style="medium", color="2E5FA3")

def thin_border():
    return Border(left=thin, right=thin, top=thin, bottom=thin)

def thick_bottom():
    return Border(left=thin, right=thin, top=thin, bottom=thick)

# ══════════════════════════════════════════════════════════════════════════════
# SHEET 1 – LAUNCH PLAN TEMPLATE
# ══════════════════════════════════════════════════════════════════════════════
ws = wb.active
ws.title = "Launch Plan Template"

# ----- column widths ---------------------------------------------------------
col_widths = {
    "A": 30,  # Section
    "B": 48,  # Task Name
    "C": 22,  # DRI (Owner)
    "D": 14,  # Workstream
    "E": 14,  # Due Date
    "F": 16,  # Status
    "G": 18,  # DoD Status
    "H": 40,  # Definition of Done
    "I": 16,  # Category
    "J": 36,  # Notes / Dependencies
}
for col, width in col_widths.items():
    ws.column_dimensions[col].width = width

# ----- title row -------------------------------------------------------------
ws.row_dimensions[1].height = 36
ws.merge_cells("A1:J1")
ws["A1"] = "HiveMQ Product Launch — Best Practice Template"
ws["A1"].fill = hfill(DARK_BLUE)
ws["A1"].font = hfont(bold=True, color=WHITE, size=14)
ws["A1"].alignment = center()

# ----- subtitle row ----------------------------------------------------------
ws.row_dimensions[2].height = 20
ws.merge_cells("A2:J2")
ws["A2"] = "Adapt this template for each product launch. Every task must have a named DRI and a completed Definition of Done before being marked Done."
ws["A2"].fill = hfill(MID_BLUE)
ws["A2"].font = hfont(italic=True, color=WHITE, size=9)
ws["A2"].alignment = center()

# ----- header row ------------------------------------------------------------
headers = ["Section", "Task Name", "DRI (Owner)", "Workstream",
           "Due Date", "Status", "DoD Status", "Definition of Done",
           "Category", "Notes / Dependencies"]
ws.row_dimensions[3].height = 28
for col_idx, h in enumerate(headers, 1):
    cell = ws.cell(row=3, column=col_idx, value=h)
    cell.fill = hfill(MID_BLUE)
    cell.font = hfont(bold=True, color=WHITE, size=10)
    cell.alignment = center()
    cell.border = thin_border()

# ─── data validation lists ───────────────────────────────────────────────────
dv_status = DataValidation(
    type="list",
    formula1='"Not Started,On Track,Delayed,Blocked,Done,Cancelled"',
    allow_blank=True, showDropDown=False
)
dv_dod = DataValidation(
    type="list",
    formula1='"Not Defined,Drafted,Approved,Met,Defined Externally"',
    allow_blank=True, showDropDown=False
)
dv_workstream = DataValidation(
    type="list",
    formula1='"PMM,Comms,Content Marketing,Demand Gen,Website,Community,Partner,Enablement,RevOps,Product,Legal,CS"',
    allow_blank=True, showDropDown=False
)
dv_category = DataValidation(
    type="list",
    formula1='"PR,AR,Blog,Social Media,Video,Webinar,Events,Email,PPC,SEO,Enablement,Internal Comms,Partners,Website,Legal,Ops,Reporting"',
    allow_blank=True, showDropDown=False
)
ws.add_data_validation(dv_status)
ws.add_data_validation(dv_dod)
ws.add_data_validation(dv_workstream)
ws.add_data_validation(dv_category)

# ─── task data ───────────────────────────────────────────────────────────────
# Format: (section, task, workstream, category, dod_description)
TASKS = [
    # ── SECTION 0: Project Planning ──────────────────────────────────────────
    ("PROJECT PLANNING", None, None, None, None),
    ("Project Planning", "Define launch scope and GA criteria", "PMM", "Ops", "Scope doc reviewed & signed off by PML + CPO"),
    ("Project Planning", "Assign single DRI per track (Ship / Enable / Launch)", "PMM", "Ops", "Each track has one named owner confirmed in writing"),
    ("Project Planning", "Ensure every task has a named DRI", "PMM", "Ops", "Zero tasks with empty assignee field at kickoff"),
    ("Project Planning", "Ensure every task has a Definition of Done", "PMM", "Ops", "DoD Status = Approved on all tasks at kickoff"),
    ("Project Planning", "Identify critical-path items and dependencies", "PMM", "Ops", "Critical path documented; blockers flagged"),
    ("Project Planning", "Meet with all stakeholders to validate task coverage", "PMM", "Ops", "Stakeholder sign-off meeting completed"),
    ("Project Planning", "Define launch KPIs and success metrics", "PMM", "Ops", "KPI doc published: pipeline target, trial sign-ups, media mentions, NPS"),
    ("Project Planning", "Publish project brief with messaging + ICP context", "PMM", "Ops", "Brief linked from project notes; all teams acknowledged"),
    ("Project Planning", "Go / No-Go gate — criteria defined", "PMM", "Ops", "Go/No-Go criteria documented; reviewed by SLT"),
    ("Project Planning", "Ensure all task owners have Asana access", "PMM", "Ops", "All DRIs can log in and see their tasks"),
    # ── SECTION 1: Pre-Launch Readiness ──────────────────────────────────────
    ("PRE-LAUNCH READINESS", None, None, None, None),
    ("Pre-Launch Readiness", "Final messaging document approved", "PMM", "Ops", "Messaging doc v-final signed off by PMM lead and CPO"),
    ("Pre-Launch Readiness", "Pricing & packaging decided and approved by SLT", "PMM", "Ops", "Pricing deck presented to SLT; approval recorded"),
    ("Pre-Launch Readiness", "Competitive intelligence brief published", "PMM", "Ops", "Competitive landscape doc shared with GTM; training delivered"),
    ("Pre-Launch Readiness", "Value framework updated for new product", "PMM", "Ops", "Value framework doc published; reviewed by Sales leadership"),
    ("Pre-Launch Readiness", "Identify GTM partners for co-launch", "Partner", "Partners", "Partner list confirmed; launch participation agreed in writing"),
    ("Pre-Launch Readiness", "Tier 1 customer quote / testimonial secured", "PMM", "Ops", "At least one approved customer quote in hand"),
    ("Pre-Launch Readiness", "Analyst pre-briefings scheduled (embargo)", "Comms", "AR", "Briefings confirmed with ≥2 tier-1 analysts"),
    ("Pre-Launch Readiness", "Press list and media pitch strategy finalized", "Comms", "PR", "Target media list finalized; embargo date confirmed"),
    ("Pre-Launch Readiness", "Go / No-Go launch decision", "PMM", "Ops", "Formal Go/No-Go meeting held; outcome documented and communicated"),
    # ── SECTION 2: SHIP – Product Readiness ──────────────────────────────────
    ("SHIP — PRODUCT READINESS", None, None, None, None),
    ("Ship – Product Readiness", "GA scope reviewed and published", "Product", "Product", "Scope doc published; engineering and PMM aligned"),
    ("Ship – Product Readiness", "Product documentation published", "Product", "Product", "Docs live on docs site before launch date"),
    ("Ship – Product Readiness", "Demo environment ready for internal use", "Product", "Product", "Demo environment accessible to SEs and CS T−3 weeks"),
    ("Ship – Product Readiness", "SLAs documented and approved", "Product", "Legal", "SLA document reviewed by Legal and published"),
    ("Ship – Product Readiness", "Security / pentest completed and report ready", "Product", "Legal", "Pentest report complete; no P0/P1 issues open at launch"),
    ("Ship – Product Readiness", "Privacy policy / DPA updated for new product", "Legal", "Legal", "Updated policy live on website; Legal sign-off recorded"),
    ("Ship – Product Readiness", "Terms & Conditions ready for paper process", "Legal", "Legal", "T&C reviewed by Legal; linked in order forms"),
    ("Ship – Product Readiness", "Milestone: Cloud MVP deployed", "Product", "Product", "MVP deployed; smoke tests passed"),
    ("Ship – Product Readiness", "Milestone: Final GA scope complete", "Product", "Product", "All GA PIC items met; sign-off from PM and Engineering lead"),
    ("Ship – Product Readiness", "Product feedback — indicative pre-GA", "Product", "Product", "Feedback from ≥3 design partners captured and triaged"),
    # ── SECTION 3: ENABLE – Field Readiness ──────────────────────────────────
    ("ENABLE — FIELD READINESS", None, None, None, None),
    ("Enable – Field Readiness", "Sales pitch / elevator pitches published", "PMM", "Enablement", "Pitches in Highspot/Confluence; reviewed by Sales leadership"),
    ("Enable – Field Readiness", "AE & SDR enablement session delivered", "Enablement", "Enablement", "Session completed; recording available; attendance ≥80%"),
    ("Enable – Field Readiness", "SE demo workflow documented and training delivered", "Enablement", "Enablement", "Demo runbook published; SE training session completed"),
    ("Enable – Field Readiness", "Proof of Value scoping questions published", "PMM", "Enablement", "PoV questions in Highspot; reviewed by SE leadership"),
    ("Enable – Field Readiness", "Qualification decision tree published", "PMM", "Enablement", "Decision tree live; shared with SDRs and AEs"),
    ("Enable – Field Readiness", "Competitive battle cards published", "PMM", "Enablement", "Battle cards in Highspot; at least 3 top competitors covered"),
    ("Enable – Field Readiness", "CEP / discovery decks updated with new product", "PMM", "Enablement", "Deck updated; reviewed by AE lead"),
    ("Enable – Field Readiness", "Demo stories updated with new product", "Enablement", "Enablement", "Demo stories live in Stories tool; tested end-to-end"),
    ("Enable – Field Readiness", "Partner enablement brief & FAQ published", "Partner", "Partners", "Partner brief sent ≥4 weeks before launch; FAQ live"),
    ("Enable – Field Readiness", "Support policy updated for new product", "CS", "Ops", "Support policy doc updated; CS team trained"),
    ("Enable – Field Readiness", "Technical support FAQ ready for internal use", "CS", "Ops", "FAQ published; CS and SE have reviewed"),
    ("Enable – Field Readiness", "Salesforce & CPQ updated", "RevOps", "Ops", "Salesforce product fields, pricing, and CPQ rules updated and tested"),
    ("Enable – Field Readiness", "Gong call-listening flow configured", "RevOps", "Ops", "Gong trackers and alerts live for new product keywords"),
    ("Enable – Field Readiness", "SDR follow-up cadence published", "Enablement", "Enablement", "Cadence in Outreach/SalesLoft; reviewed by SDR manager"),
    ("Enable – Field Readiness", "Lead flow for inbound requests tested", "RevOps", "Ops", "Lead flow tested end-to-end from form to CRM to SDR notification"),
    ("Enable – Field Readiness", "Reporting dashboard live", "RevOps", "Reporting", "Dashboard published; accessible to Marketing and Sales leadership"),
    ("Enable – Field Readiness", "Milestone: SEs ready for GA", "Enablement", "Enablement", "SE lead confirms team is ready; confirmed in writing"),
    ("Enable – Field Readiness", "Milestone: AEs & SDRs ready for GA", "Enablement", "Enablement", "Sales lead confirms team is ready; confirmed in writing"),
    # ── SECTION 4: Communications & PR ───────────────────────────────────────
    ("COMMUNICATIONS & PR", None, None, None, None),
    ("Communications & PR", "Press release drafted and approved", "Comms", "PR", "PR approved by Legal, PMM lead, and CPO; embargoed copy sent"),
    ("Communications & PR", "Press release distributed on launch day", "Comms", "PR", "PR wire live; at least 3 media mentions within 48 hours"),
    ("Communications & PR", "Media pitches sent to target list", "Comms", "PR", "Pitches sent to ≥10 journalists; tracking in media log"),
    ("Communications & PR", "Contributed article submitted to trade press", "Comms", "PR", "Article submitted to ≥1 tier-1 publication"),
    ("Communications & PR", "Analyst briefings completed (post-embargo)", "Comms", "AR", "Briefings done; analyst quotes/validation secured"),
    ("Communications & PR", "Internal FAQ published pre-launch", "Comms", "Internal Comms", "FAQ live on intranet; all GTM teams have read and acknowledged"),
    ("Communications & PR", "Internal Slack announcement on launch day", "Comms", "Internal Comms", "Announcement posted in #company-all; includes social share CTA"),
    ("Communications & PR", "Social media launch announcements published", "Comms", "Social Media", "Posts live on LinkedIn, Twitter/X; engagement tracked for 48h"),
    ("Communications & PR", "Pre-launch social teasers (coming soon series)", "Comms", "Social Media", "≥3 teaser posts published in weeks T−4 to T−1"),
    ("Communications & PR", "Executive / founder social posts on launch day", "Comms", "Social Media", "Post from CEO/CPO published and engaged with by team"),
    ("Communications & PR", "Customer newsletter — launch edition", "Comms", "Email", "Newsletter sent; open rate tracked"),
    ("Communications & PR", "Prospect email on launch day", "Comms", "Email", "Email sent; open/click rates tracked in HubSpot"),
    ("Communications & PR", "Partner newsletter sent", "Partner", "Email", "Newsletter sent to partner list; forwarding CTA included"),
    # ── SECTION 5: Content Marketing ─────────────────────────────────────────
    ("CONTENT MARKETING", None, None, None, None),
    ("Content Marketing", "Pre-launch blog post series (2–3 posts)", "Content Marketing", "Blog", "≥2 posts published T−4 to T−1 weeks; SEO-optimized"),
    ("Content Marketing", "Launch announcement blog post", "Content Marketing", "Blog", "Post live on launch day; shared via newsletter and social"),
    ("Content Marketing", "Product explainer video produced and published", "Content Marketing", "Video", "Video live on website and YouTube by launch day"),
    ("Content Marketing", "Customer testimonial / case study asset ready", "Content Marketing", "Case Study", "Quote or case study approved by customer legal; published"),
    ("Content Marketing", "Analyst quote secured and cleared for use", "Comms", "AR", "Quote approved by analyst firm; ready for use in all assets"),
    ("Content Marketing", "Data sheet / one-pager updated for new product", "PMM", "Data Sheet", "Data sheet published in Highspot and on website"),
    ("Content Marketing", "Content syndication placement confirmed", "Content Marketing", "Syndication", "Syndication partner confirmed; article scheduled for launch week"),
    ("Content Marketing", "Post-launch content calendar (8 weeks)", "Content Marketing", "Blog", "8-week content calendar approved; tasks created in Asana"),
    ("Content Marketing", "Post-launch blog series (T+2 to T+8 weeks)", "Content Marketing", "Blog", "≥3 post-launch posts published per content calendar"),
    # ── SECTION 6: Demand Generation ─────────────────────────────────────────
    ("DEMAND GENERATION", None, None, None, None),
    ("Demand Generation", "PPC ads updated with new product messaging", "Demand Gen", "PPC", "Updated ads live; QA passed; tracking verified"),
    ("Demand Generation", "Launch webinar planned and promoted", "Demand Gen", "Webinars", "Webinar registered ≥100 attendees; recording published post-event"),
    ("Demand Generation", "Sponsored webinar options evaluated", "Demand Gen", "Webinars", "Decision made (run/pass); documented with rationale"),
    ("Demand Generation", "Events in H1/H2 reviewed for launch tie-in", "Demand Gen", "Events", "Events list reviewed; launch messaging integrated into ≥2 events"),
    ("Demand Generation", "Speaking / sponsorship opportunities identified", "Demand Gen", "Events", "≥1 speaking submission or sponsorship for launch quarter"),
    ("Demand Generation", "Launch event activation executed (if applicable)", "Demand Gen", "Events", "Event debrief completed; leads captured in CRM"),
    ("Demand Generation", "New paid channel options evaluated", "Demand Gen", "PPC", "Decision documented; test budget allocated if proceeding"),
    ("Demand Generation", "ABM campaign for tier-1 accounts launched", "Demand Gen", "ABM", "ABM campaign live; account list finalized with Sales"),
    ("Demand Generation", "Post-launch nurture sequence activated", "Demand Gen", "Nurture", "Nurture sequence live in HubSpot; ≥3-step flow for leads"),
    # ── SECTION 7: Website & Product Experience ───────────────────────────────
    ("WEBSITE & PRODUCT EXPERIENCE", None, None, None, None),
    ("Website & Product Experience", "Product page updated with GA features and content", "Website", "Website", "Page live; reviewed by PMM and Design; mobile QA passed"),
    ("Website & Product Experience", "Product page CTA updated for launch (Contact Sales)", "Website", "Website", "CTA button live and tested; HubSpot form connected"),
    ("Website & Product Experience", "Homepage hero / banner updated on launch day", "Website", "Website", "Homepage takeover live at launch time; reverted after 2 weeks"),
    ("Website & Product Experience", "New landing page for launch CTA created", "Website", "Website", "Landing page live; form to CRM flow tested end-to-end"),
    ("Website & Product Experience", "Existing product pages updated", "Website", "Website", "All related pages reviewed and updated; no broken links"),
    ("Website & Product Experience", "HubSpot form tested (form → CRM → notification)", "RevOps", "Ops", "Form submission tested; CRM record created; SDR notified"),
    ("Website & Product Experience", "In-product announcement configured", "Product", "Product", "In-app banner or tooltip live for existing users on launch day"),
    ("Website & Product Experience", "Product page customer testimonials added", "PMM", "Website", "≥1 customer quote or case study excerpt live on product page"),
    ("Website & Product Experience", "Product page FAQ section published", "PMM", "Website", "FAQ live; reviewed by CS and PMM for accuracy"),
    ("Website & Product Experience", "Interactive demo or product tour published", "Product", "Website", "Demo tour live; tested on desktop and mobile"),
    # ── SECTION 8: Community, Partners & Influencers ─────────────────────────
    ("COMMUNITY, PARTNERS & INFLUENCERS", None, None, None, None),
    ("Community, Partners & Influencers", "Pre-launch influencer outreach (T−6 weeks)", "PMM", "Partners", "≥3 influencers briefed under embargo; social plan agreed"),
    ("Community, Partners & Influencers", "Discord / community channel announcements", "Community", "Community", "Announcement posted in all relevant channels on launch day"),
    ("Community, Partners & Influencers", "Partner enablement FAQ finalized and shared", "Partner", "Partners", "Partner FAQ sent ≥4 weeks before launch"),
    ("Community, Partners & Influencers", "Partner co-marketing activities confirmed", "Partner", "Partners", "Partner activities agreed in writing; tasks in Asana"),
    ("Community, Partners & Influencers", "Post-launch influencer video / content series", "PMM", "Partners", "≥1 influencer post/video published T+2 to T+4 weeks"),
    # ── SECTION 9: Post-Launch & Measurement ─────────────────────────────────
    ("POST-LAUNCH & MEASUREMENT", None, None, None, None),
    ("Post-Launch & Measurement", "T+1 internal comms — results snapshot", "Comms", "Internal Comms", "Snapshot posted in #company-all within 24h of launch"),
    ("Post-Launch & Measurement", "T+7 analyst follow-up and thank-you", "Comms", "AR", "Follow-up sent to all briefed analysts within 7 days"),
    ("Post-Launch & Measurement", "T+14 customer success check-in", "CS", "Ops", "CS team has reached out to all launch-day sign-ups"),
    ("Post-Launch & Measurement", "T+30 launch results published (internal)", "PMM", "Reporting", "Results doc published vs. KPIs; shared with SLT"),
    ("Post-Launch & Measurement", "Launch retrospective completed", "PMM", "Ops", "Retro held within 2 weeks of launch; action items documented"),
    ("Post-Launch & Measurement", "Post-launch reporting dashboard live and reviewed", "RevOps", "Reporting", "Dashboard reviewed in launch debrief; owners assigned to gaps"),
    ("Post-Launch & Measurement", "Learnings incorporated into next launch template", "PMM", "Ops", "Template updated in Asana; changes communicated to team"),
]

STATUS_COLOR = {
    "Not Started": WHITE,
    "On Track":    GREEN,
    "Delayed":     YELLOW,
    "Blocked":     RED_LIGHT,
    "Done":        GREEN,
    "Cancelled":   GRAY,
}

DOD_COLOR = {
    "Not Defined":         RED_LIGHT,
    "Drafted":             YELLOW,
    "Approved":            LIGHT_BLUE,
    "Met":                 GREEN,
    "Defined Externally":  GRAY,
}

SECTION_COLORS = {
    "PROJECT PLANNING":                   "1F3864",
    "PRE-LAUNCH READINESS":               "2E5FA3",
    "SHIP — PRODUCT READINESS":           "1F6B75",
    "ENABLE — FIELD READINESS":           "375623",
    "COMMUNICATIONS & PR":                "7B3F00",
    "CONTENT MARKETING":                  "7B2D8B",
    "DEMAND GENERATION":                  "B45309",
    "WEBSITE & PRODUCT EXPERIENCE":       "0F4C81",
    "COMMUNITY, PARTNERS & INFLUENCERS":  "7B3355",
    "POST-LAUNCH & MEASUREMENT":          "374151",
}

row = 4
alt = False
for item in TASKS:
    section, task, workstream, category, dod = item

    if task is None:
        # Section header row
        ws.row_dimensions[row].height = 24
        ws.merge_cells(f"A{row}:J{row}")
        cell = ws.cell(row=row, column=1, value=section)
        color = SECTION_COLORS.get(section, MID_BLUE)
        cell.fill = hfill(color)
        cell.font = hfont(bold=True, color=WHITE, size=10)
        cell.alignment = left()
        cell.border = thick_bottom()
        alt = False
    else:
        ws.row_dimensions[row].height = 28
        row_fill = hfill(ALT_ROW if alt else WHITE)
        alt = not alt

        values = [section, task, "", workstream, "", "Not Started", "Not Defined", dod or "", category or "", ""]
        for col_idx, val in enumerate(values, 1):
            cell = ws.cell(row=row, column=col_idx, value=val)
            cell.fill = row_fill
            cell.font = hfont(size=9)
            cell.alignment = left()
            cell.border = thin_border()
            if col_idx in (1, 4):
                cell.alignment = center()

        # Status dropdown
        dv_status.add(ws.cell(row=row, column=6))
        # DoD dropdown
        dv_dod.add(ws.cell(row=row, column=7))
        # Workstream dropdown
        dv_workstream.add(ws.cell(row=row, column=4))
        # Category dropdown
        dv_category.add(ws.cell(row=row, column=9))

    row += 1

# freeze header
ws.freeze_panes = "A4"

# auto-filter on header row
ws.auto_filter.ref = f"A3:J{row - 1}"

# ══════════════════════════════════════════════════════════════════════════════
# SHEET 2 – FIELD REFERENCE
# ══════════════════════════════════════════════════════════════════════════════
ref = wb.create_sheet("Field Reference")
ref.column_dimensions["A"].width = 22
ref.column_dimensions["B"].width = 22
ref.column_dimensions["C"].width = 42

ref.merge_cells("A1:C1")
ref["A1"] = "Field Reference — Allowed Values"
ref["A1"].fill = hfill(DARK_BLUE)
ref["A1"].font = hfont(bold=True, color=WHITE, size=12)
ref["A1"].alignment = center()
ref.row_dimensions[1].height = 28

headers = ["Field", "Value", "Meaning"]
for ci, h in enumerate(headers, 1):
    c = ref.cell(row=2, column=ci, value=h)
    c.fill = hfill(MID_BLUE)
    c.font = hfont(bold=True, color=WHITE)
    c.alignment = center()
    c.border = thin_border()

reference_data = [
    ("Status", "Not Started", "Task not yet begun"),
    ("Status", "On Track", "Task in progress and on schedule"),
    ("Status", "Delayed", "Task is behind schedule — needs attention"),
    ("Status", "Blocked", "Task cannot proceed — escalate immediately"),
    ("Status", "Done", "Task complete and DoD met"),
    ("Status", "Cancelled", "Task removed from scope — reason in Notes"),
    ("", "", ""),
    ("DoD Status", "Not Defined", "No Definition of Done written — must be fixed at kickoff"),
    ("DoD Status", "Drafted", "DoD written but not yet approved by stakeholder"),
    ("DoD Status", "Approved", "DoD approved — task is ready to be worked"),
    ("DoD Status", "Met", "DoD criteria satisfied — task can be marked Done"),
    ("DoD Status", "Defined Externally", "DoD lives in another doc/system (link in Notes)"),
    ("", "", ""),
    ("Key Rules", "DRI", "Every task must have exactly one named owner. No team names."),
    ("Key Rules", "Due Date", "All tasks must have a due date before kickoff gate"),
    ("Key Rules", "Partner tasks", "Partner enablement must be due ≥4 weeks before launch"),
    ("Key Rules", "Influencer tasks", "Influencer outreach must be due ≥6 weeks before launch"),
    ("Key Rules", "Go/No-Go", "Go/No-Go criteria must be documented ≥2 weeks before launch"),
    ("Key Rules", "Retro", "Retro must be scheduled T+7 days; results posted T+30"),
    ("Key Rules", "KPIs", "Success metrics must be defined before Pre-Launch Readiness closes"),
]

for ri, (f, v, m) in enumerate(reference_data, 3):
    ref.row_dimensions[ri].height = 20
    bg = WHITE if ri % 2 == 0 else GRAY
    for ci, val in enumerate([f, v, m], 1):
        c = ref.cell(row=ri, column=ci, value=val)
        c.fill = hfill(bg)
        c.font = hfont(size=9, bold=(ci == 1 and f != ""))
        c.alignment = left()
        c.border = thin_border()

# ══════════════════════════════════════════════════════════════════════════════
# SHEET 3 – KPI TRACKER
# ══════════════════════════════════════════════════════════════════════════════
kpi = wb.create_sheet("KPI Tracker")
kpi.column_dimensions["A"].width = 36
kpi.column_dimensions["B"].width = 22
kpi.column_dimensions["C"].width = 16
kpi.column_dimensions["D"].width = 16
kpi.column_dimensions["E"].width = 16
kpi.column_dimensions["F"].width = 36

kpi.merge_cells("A1:F1")
kpi["A1"] = "Launch KPI Tracker — Define Before Pre-Launch Readiness Closes"
kpi["A1"].fill = hfill(DARK_BLUE)
kpi["A1"].font = hfont(bold=True, color=WHITE, size=12)
kpi["A1"].alignment = center()
kpi.row_dimensions[1].height = 28

kpi_headers = ["Metric", "Owner", "Target", "T+30 Actual", "T+90 Actual", "Notes"]
for ci, h in enumerate(kpi_headers, 1):
    c = kpi.cell(row=2, column=ci, value=h)
    c.fill = hfill(MID_BLUE)
    c.font = hfont(bold=True, color=WHITE)
    c.alignment = center()
    c.border = thin_border()
kpi.row_dimensions[2].height = 24

kpi_metrics = [
    ("Pipeline generated (new opportunities)", "PMM", "", "", "", ""),
    ("Trial / free-tier sign-ups on launch day", "PMM", "", "", "", ""),
    ("Trial sign-ups — week 1", "PMM", "", "", "", ""),
    ("Trial sign-ups — T+30", "PMM", "", "", "", ""),
    ("Media mentions (earned)", "Comms", "", "", "", ""),
    ("PR wire pick-ups", "Comms", "", "", "", ""),
    ("Website traffic to product page — launch week", "Website", "", "", "", ""),
    ("Landing page conversion rate", "Demand Gen", "", "", "", ""),
    ("Webinar registrations", "Demand Gen", "", "", "", ""),
    ("Webinar attendees", "Demand Gen", "", "", "", ""),
    ("Blog post views — launch announcement", "Content Marketing", "", "", "", ""),
    ("Social impressions — launch day", "Comms", "", "", "", ""),
    ("Social engagements — launch day", "Comms", "", "", "", ""),
    ("Email open rate — prospect launch email", "Demand Gen", "", "", "", ""),
    ("Email click-through rate — prospect launch email", "Demand Gen", "", "", "", ""),
    ("Analyst sentiment (qualitative)", "Comms", "", "", "", ""),
    ("Customer NPS / satisfaction at T+30", "CS", "", "", "", ""),
    ("Partner-sourced leads", "Partner", "", "", "", ""),
    ("Sales enablement completion rate (AE/SDR)", "Enablement", "", "", "", ""),
    ("SE demo readiness rate", "Enablement", "", "", "", ""),
]

for ri, row_data in enumerate(kpi_metrics, 3):
    kpi.row_dimensions[ri].height = 22
    bg = WHITE if ri % 2 == 0 else GRAY
    for ci, val in enumerate(row_data, 1):
        c = kpi.cell(row=ri, column=ci, value=val)
        c.fill = hfill(bg)
        c.font = hfont(size=9)
        c.alignment = left()
        c.border = thin_border()

kpi.freeze_panes = "A3"

# ── save ──────────────────────────────────────────────────────────────────────
wb.save("launch-best-practice-template.xlsx")
print("Done — file saved.")
