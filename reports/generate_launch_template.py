#!/usr/bin/env python3
"""Generates product-launch-template.xlsx from the best-practice analysis."""

import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

# ── colour palette ──────────────────────────────────────────────────────────
CLR = {
    "header_bg":   "1F3864",   # dark navy
    "header_fg":   "FFFFFF",
    "section_bg":  "BDD7EE",   # mid-blue
    "section_fg":  "1F3864",
    "gate_bg":     "FFD966",   # amber  – milestone / gate rows
    "gate_fg":     "7F6000",
    "removed_bg":  "F2F2F2",
    "alt_row":     "EBF3FB",
    "border":      "9DC3E6",
}

def fill(hex_): return PatternFill("solid", fgColor=hex_)
def font(hex_, bold=False, sz=10): return Font(color=hex_, bold=bold, size=sz)
def border():
    s = Side(style="thin", color=CLR["border"])
    return Border(left=s, right=s, top=s, bottom=s)

# ── section / task definitions ───────────────────────────────────────────────
# Each entry: (section_label, is_section_header, task_name, workstream, category, notes)
TEMPLATE_ROWS = [
    # ── PRE-LAUNCH PLANNING ─────────────────────────────────────────────────
    ("PRE-LAUNCH PLANNING", True, "", "", "", ""),
    ("", False, "[GATE] Messaging Doc — Reviewed & Approved", "PMM", "Internal Comms", "Blocking gate. Must complete before any GTM activation."),
    ("", False, "[GATE] Pricing & Packaging — Approved by SLT", "PMM / Product", "Ops", "Blocking gate."),
    ("", False, "[GATE] GA Scope — Reviewed & Published", "Product", "Product", "Blocking gate."),
    ("", False, "Determine GTM Partners", "Partner", "Partners", ""),
    ("", False, "Value Framework — Updated", "PMM", "Resource", ""),
    ("", False, "Competitive Intelligence — Shared with GTM", "PMM", "Enablement", ""),
    ("", False, "Elevator Pitches — Published", "PMM", "Enablement", ""),
    ("", False, "Pricing page / Product page 'Coming Soon'", "Website", "Website", ""),
    ("", False, "Define Launch KPIs & Success Metrics", "PMM", "Ops", "E.g. pipeline influenced, trials, demo requests, press hits."),
    ("", False, "Launch Dashboard — Live in Salesforce / Mixpanel", "RevOps", "Ops", "Baseline set before launch day."),
    # ── PRODUCT & SHIP ──────────────────────────────────────────────────────
    ("PRODUCT & SHIP", True, "", "", "", ""),
    ("", False, "GA Scope — Implemented & Code-Complete", "Product", "Product", "Engineering owner required."),
    ("", False, "Pentest / Security Review — Completed", "Security", "Product", ""),
    ("", False, "SLAs — Documented", "Product", "Product", ""),
    ("", False, "Privacy Policy / DPA — Updated", "Legal", "Legal", ""),
    ("", False, "Terms & Conditions — Updated", "Legal", "Legal", ""),
    ("", False, "Support Policy — Updated", "Customer Success", "Enablement", ""),
    ("", False, "Product Documentation — Published", "Product", "Resource", ""),
    ("", False, "Demo Environment — Ready for Internal Use", "Product", "Product", ""),
    ("", False, "[MILESTONE] Product Ready for GA", "Product", "Product", "All Ship tasks complete."),
    # ── COMMUNICATIONS ──────────────────────────────────────────────────────
    ("COMMUNICATIONS", True, "", "", "", ""),
    ("", False, "PR — Press Release", "Comms", "PR", ""),
    ("", False, "PR — Media Pitch", "Comms", "PR", ""),
    ("", False, "AR — Analyst Briefings", "Comms", "AR", ""),
    ("", False, "Internal FAQ — Published on Slack/Confluence", "Comms", "Internal Comms", ""),
    ("", False, "Internal Slack Announcement", "Comms", "Internal Comms", "On launch day."),
    # ── CONTENT MARKETING ───────────────────────────────────────────────────
    ("CONTENT MARKETING", True, "", "", "", ""),
    ("", False, "Blog — Pre-launch teaser series", "Content Marketing", "Blog", ""),
    ("", False, "Blog — Launch announcement", "Content Marketing", "Blog", ""),
    ("", False, "Blog — Post-launch technical deep-dive", "Content Marketing", "Blog", ""),
    ("", False, "Video — Product explainer", "Content Marketing", "Video", ""),
    ("", False, "Customer quote / testimonial", "Content Marketing", "Customer Quote", "Source from private preview users."),
    ("", False, "Analyst quote", "Content Marketing", "AR", ""),
    ("", False, "Data sheet — Updated", "PMM", "Data Sheet", ""),
    ("", False, "Content syndication — Scheduled", "Content Marketing", "Syndication", ""),
    # ── DEMAND GENERATION ───────────────────────────────────────────────────
    ("DEMAND GENERATION", True, "", "", "", ""),
    ("", False, "PPC / Paid Ads — Updated", "Demand Gen", "PPC", ""),
    ("", False, "Webinar — In-house launch webinar", "Demand Gen", "Webinars", ""),
    ("", False, "Webinar — Sponsored / partner webinar scoped", "Demand Gen", "Webinars", ""),
    ("", False, "Email — Prospect announcement", "Demand Gen", "External Comms", ""),
    ("", False, "Email — Customer newsletter", "Demand Gen", "External Comms", ""),
    ("", False, "Email — Partner newsletter", "Partner", "External Comms", ""),
    ("", False, "ABM — Target account list + play defined", "Demand Gen", "ABM", ""),
    # ── WEBSITE & PRODUCT MARKETING ─────────────────────────────────────────
    ("WEBSITE & PRODUCT MARKETING", True, "", "", "", ""),
    ("", False, "Homepage hero / takeover — Live on launch day", "Website", "Website", ""),
    ("", False, "Product page — Full GA content + testimonials", "Website", "Website", ""),
    ("", False, "Product page — FAQs updated", "Website", "Website", ""),
    ("", False, "New landing page for primary CTA", "Website", "Website", ""),
    ("", False, "In-product announcement — Configured", "Product", "Product", ""),
    ("", False, "Product page interactive demo", "Website", "Website", ""),
    # ── SOCIAL & COMMUNITY ──────────────────────────────────────────────────
    ("SOCIAL & COMMUNITY", True, "", "", "", ""),
    ("", False, "Social — Launch day announcement posts", "Comms", "Social Media", "LinkedIn, X, etc."),
    ("", False, "Social — Post series (pre-launch hype)", "Content Marketing", "Social Media", ""),
    ("", False, "Social — Post series (post-launch value)", "Content Marketing", "Social Media", ""),
    ("", False, "Influencer / advocate engagement — Pre-launch", "Community", "Influencers", ""),
    ("", False, "Influencer / advocate engagement — Post-launch", "Community", "Influencers", ""),
    ("", False, "Community channels announcement (Discord, etc.)", "Community", "Community", ""),
    ("", False, "Event activation — Conference / sponsored event", "Demand Gen", "Events", ""),
    # ── ENABLEMENT ──────────────────────────────────────────────────────────
    ("ENABLEMENT", True, "", "", "", ""),
    ("", False, "GTM All Hands — Presentation delivered", "PMM", "Enablement", ""),
    ("", False, "Sales: Messaging guide shared with AEs & SDRs", "PMM", "Enablement", ""),
    ("", False, "Sales: Demo stories — Updated", "PMM", "Enablement", ""),
    ("", False, "Sales: Elevator pitches — Published", "PMM", "Enablement", ""),
    ("", False, "Sales: Qualifiers / decision tree — Published", "PMM", "Enablement", ""),
    ("", False, "Sales: CEP deck — Updated", "PMM", "Enablement", ""),
    ("", False, "Sales: Competition training — Delivered", "PMM", "Enablement", ""),
    ("", False, "SE: Demo environment + workflow — Documented", "Solution Engineering", "Enablement", ""),
    ("", False, "SE: Proof of Value scoping questions — Published", "Solution Engineering", "Enablement", ""),
    ("", False, "SE: Deep-dive deck — Ready", "PMM", "Enablement", ""),
    ("", False, "Internal learning module / certification — Shared", "PMM", "Enablement", ""),
    ("", False, "[MILESTONE] Sales Enablement — AEs & SDRs Ready", "PMM", "Enablement", "Blocking gate for launch."),
    ("", False, "[MILESTONE] Technical Enablement — SEs Ready", "Solution Engineering", "Enablement", "Blocking gate for launch."),
    # ── OPERATIONS & REV OPS ────────────────────────────────────────────────
    ("OPERATIONS & REVOPS", True, "", "", "", ""),
    ("", False, "Salesforce / CPQ — Updated for new product", "RevOps", "Ops", ""),
    ("", False, "Lead flow — Preview/trial request routing configured", "RevOps", "Ops", ""),
    ("", False, "SDR follow-up cadence — Built and activated", "SDR", "Ops", ""),
    ("", False, "Gong flow — Contact Sales request configured", "RevOps", "Ops", ""),
    ("", False, "Partner enablement & FAQ — Published", "Partner", "Enablement", ""),
    ("", False, "Legal links — Updated in order forms", "Legal", "Legal", ""),
    ("", False, "Pulse reporting dashboard — Live", "RevOps", "Ops", ""),
    # ── LAUNCH DAY ──────────────────────────────────────────────────────────
    ("LAUNCH DAY", True, "", "", "", ""),
    ("", False, "[GATE] Go / No-Go Decision", "PMM", "Ops", "All blocking gates must be complete. Named DRI signs off."),
    ("", False, "Launch day runbook — Shared with all DRIs", "PMM", "Internal Comms", "Hour-by-hour sequence."),
    ("", False, "Blog post — Live", "Content Marketing", "Blog", ""),
    ("", False, "Social announcements — Published", "Comms", "Social Media", ""),
    ("", False, "Internal Slack announcement + share CTA", "Comms", "Internal Comms", ""),
    ("", False, "Prospect email — Sent", "Demand Gen", "External Comms", ""),
    ("", False, "Customer email — Sent", "Demand Gen", "External Comms", ""),
    ("", False, "Homepage hero — Live", "Website", "Website", ""),
    ("", False, "Product page CTA changed to 'Contact Sales'", "Website", "Website", ""),
    ("", False, "PR — Press release embargo lifted", "Comms", "PR", ""),
    # ── POST-LAUNCH ─────────────────────────────────────────────────────────
    ("POST-LAUNCH & MEASUREMENT", True, "", "", "", ""),
    ("", False, "30-day KPI review — Completed", "PMM", "Ops", "Pipeline influenced, demos, trials, press."),
    ("", False, "90-day KPI review — Completed", "PMM", "Ops", ""),
    ("", False, "Post-launch blog series — Published", "Content Marketing", "Blog", ""),
    ("", False, "Analyst fall briefing — Scheduled", "Comms", "AR", ""),
    ("", False, "Customer case study / proof point — In progress", "Content Marketing", "Case Study", ""),
    ("", False, "Podcast / co-marketing follow-through", "Content Marketing", "Podcast", ""),
    ("", False, "[GATE] Launch Retro — Completed", "PMM", "Ops", "Schedule at launch date + 2 weeks. Mandatory."),
]

STATUS_OPTIONS = '"On Track,Not Scheduled,Deferred,Delayed,Completed,Blocked,Cancelled"'
DOD_OPTIONS    = '"Not Defined,Drafted,Approved,Met,Defined Externally"'

# ── column definitions ────────────────────────────────────────────────────────
COLS = [
    ("Section",           20),
    ("Task Name",         52),
    ("Workstream",        20),
    ("Category",          18),
    ("Owner",             20),
    ("Due Date",          13),
    ("Task Status",       16),
    ("DoD Status",        16),
    ("Notes / Definition of Done",  42),
]

def make_workbook(path):
    wb = openpyxl.Workbook()

    # ── TEMPLATE sheet ───────────────────────────────────────────────────────
    ws = wb.active
    ws.title = "Launch Template"
    ws.freeze_panes = "A3"

    # title row
    ws.merge_cells("A1:I1")
    title_cell = ws["A1"]
    title_cell.value = "Product Launch Best-Practice Template  |  HiveMQ GTM"
    title_cell.fill = fill(CLR["header_bg"])
    title_cell.font = font(CLR["header_fg"], bold=True, sz=13)
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    # column headers (row 2)
    for col_idx, (label, width) in enumerate(COLS, start=1):
        c = ws.cell(row=2, column=col_idx, value=label)
        c.fill = fill(CLR["header_bg"])
        c.font = font(CLR["header_fg"], bold=True)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border()
        ws.column_dimensions[get_column_letter(col_idx)].width = width
    ws.row_dimensions[2].height = 30

    # data rows
    data_row = 3
    alt = False
    gate_rows = []    # row numbers of gate/milestone rows

    for (section, is_header, task, wstream, cat, notes) in TEMPLATE_ROWS:
        if is_header:
            ws.merge_cells(f"A{data_row}:I{data_row}")
            c = ws.cell(row=data_row, column=1, value=section)
            c.fill = fill(CLR["section_bg"])
            c.font = font(CLR["section_fg"], bold=True, sz=10)
            c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
            c.border = border()
            ws.row_dimensions[data_row].height = 18
            data_row += 1
            alt = False
            continue

        is_gate = task.startswith("[GATE]") or task.startswith("[MILESTONE]")
        row_fill = fill(CLR["gate_bg"]) if is_gate else (fill(CLR["alt_row"]) if alt else PatternFill())

        values = [section, task, wstream, cat, "", "", "", "", notes]
        for col_idx, val in enumerate(values, start=1):
            c = ws.cell(row=data_row, column=col_idx, value=val)
            c.fill = row_fill
            c.font = font(CLR["gate_fg"] if is_gate else "000000",
                          bold=is_gate)
            c.alignment = Alignment(vertical="center", wrap_text=(col_idx in (2, 9)))
            c.border = border()

        ws.row_dimensions[data_row].height = 16 if not is_gate else 18

        if is_gate:
            gate_rows.append(data_row)
        alt = not alt
        data_row += 1

    # data validations
    last_row = data_row - 1
    dv_status = DataValidation(type="list", formula1=STATUS_OPTIONS, allow_blank=True)
    dv_dod    = DataValidation(type="list", formula1=DOD_OPTIONS, allow_blank=True)
    dv_date   = DataValidation(type="date", allow_blank=True)

    dv_status.sqref = f"G3:G{last_row}"
    dv_dod.sqref    = f"H3:H{last_row}"
    dv_date.sqref   = f"F3:F{last_row}"

    ws.add_data_validation(dv_status)
    ws.add_data_validation(dv_dod)
    ws.add_data_validation(dv_date)

    ws.sheet_view.showGridLines = True
    ws.print_title_rows = "1:2"

    # ── LEGEND sheet ─────────────────────────────────────────────────────────
    legend = wb.create_sheet("Legend & How To Use")
    legend_data = [
        ("FIELD", "VALUES / GUIDANCE"),
        ("Task Status", "On Track | Not Scheduled | Deferred | Delayed | Completed | Blocked | Cancelled"),
        ("DoD Status",  "Not Defined → Drafted → Approved → Met | Defined Externally"),
        ("Workstream",  "PMM | Comms | Content Marketing | Demand Gen | Website | Community | Partner | "
                        "Product | RevOps | SDR | Enablement | Solution Engineering | Legal | Security | Customer Success"),
        ("Category",    "Blog | PR | AR | Video | Social Media | Events | Webinars | PPC | ABM | "
                        "Internal Comms | External Comms | Enablement | Ops | Website | Product | "
                        "Resource | Data Sheet | Case Study | Podcast | Partners | Legal | Syndication"),
        ("", ""),
        ("RULE", "DESCRIPTION"),
        ("[GATE] tasks",    "Blocking. All [GATE] tasks in a section must be Completed before proceeding to next phase."),
        ("[MILESTONE] tasks", "Checkpoint. Named DRI must sign off. Mark Go/No-Go before launch day."),
        ("Owner field",     "Every task must have a named single owner. Unowned tasks = at risk."),
        ("Due Date",        "All tasks must have a due date. Undated tasks are not scheduled."),
        ("Retro",           "Must be scheduled as a task on Day 1 of the project. Date = Launch + 14 days."),
        ("", ""),
        ("SECTION GUIDE", ""),
        ("Pre-Launch Planning",         "Strategy gates — messaging, pricing, scope, KPIs. Nothing ships without these."),
        ("Product & Ship",              "Engineering, legal, security, and documentation readiness."),
        ("Communications",              "PR, AR, internal comms."),
        ("Content Marketing",           "Blog, video, proof points (customer quotes, case studies)."),
        ("Demand Generation",           "Paid, webinars, email, ABM."),
        ("Website & Product Marketing", "Homepage, product page, CTAs, landing pages."),
        ("Social & Community",          "Organic social, influencers, Discord/community channels, events."),
        ("Enablement",                  "Sales (AE, SDR), SE, and support readiness. Two milestone gates required."),
        ("Operations & RevOps",         "CRM, lead flow, SDR cadence, reporting dashboard."),
        ("Launch Day",                  "Runbook + activation tasks. Treat as a ceremony."),
        ("Post-Launch & Measurement",   "30/60/90-day KPI reviews, retro, post-launch content, analyst follow-through."),
    ]
    legend.column_dimensions["A"].width = 30
    legend.column_dimensions["B"].width = 80
    for r_idx, (a, b) in enumerate(legend_data, start=1):
        ca = legend.cell(row=r_idx, column=1, value=a)
        cb = legend.cell(row=r_idx, column=2, value=b)
        if a in ("FIELD", "RULE", "SECTION GUIDE"):
            for c in (ca, cb):
                c.fill = fill(CLR["header_bg"])
                c.font = font(CLR["header_fg"], bold=True)
        elif a.startswith("["):
            ca.font = Font(bold=True, color=CLR["gate_fg"])
            ca.fill = fill(CLR["gate_bg"])
        cb.alignment = Alignment(wrap_text=True, vertical="top")
        legend.row_dimensions[r_idx].height = 18

    # ── GAP ANALYSIS sheet ───────────────────────────────────────────────────
    gap = wb.create_sheet("Gap Analysis")
    gap_headers = ["Gap / Missing Element", "P1 Promotions Plan", "P2 Blue Launch (Best)", "P3 Consolidated Plan", "Proposed Fix"]
    gap_data = [
        ("Success KPIs defined as tasks",           "✗ Missing", "✗ Missing", "✗ Missing",        "Add 'Define Launch KPIs' gate task in Pre-Launch section"),
        ("Named DRI on every task",                 "✗ ~75% unowned", "✓ Good coverage", "✗ Many unowned", "Require assignee before task can be 'On Track'"),
        ("Go/No-Go gate",                           "✗ Missing", "✗ Missing", "✓ Present",         "Add to Launch Day section of every project"),
        ("Functional section structure",            "✗ Temporal only", "✓ By workstream",  "✓ By track",    "Adopt functional sections (Blue model)"),
        ("Retro task",                              "✗ Missing", "✓ Present", "✗ Missing",         "Schedule on Day 1 at Launch + 14 days"),
        ("SDR cadence / lead flow",                 "✗ Missing", "Partial (incomplete)", "✗ Missing", "Add to Ops & RevOps section as required tasks"),
        ("Launch reporting dashboard",              "✗ Missing", "✓ Present", "Partial",           "Make 'Launch dashboard live' a gate before launch day"),
        ("Legal/compliance tasks",                  "✗ Missing", "✗ Missing", "✓ Present",         "Include Privacy Policy, T&Cs, Support Policy in Product & Ship section"),
        ("Pricing locked as explicit gate",         "✗ Missing", "Partial (incomplete)", "✓ Present", "Add [GATE] Pricing Approved to Pre-Launch section"),
        ("Customer proof point (quote/case study)", "Unassigned", "Partial (incomplete)", "✗ Missing", "Assign owner in Content Marketing section pre-launch"),
        ("Post-launch content series",              "Listed, unowned", "Partial", "✗ Missing",     "Require at least 2 post-launch content tasks with due dates"),
        ("DoD Status field on tasks",               "✗ Missing", "✗ Missing", "✓ Present",         "Apply DoD Status custom field to all launch projects"),
        ("Meta-planning layer (audit tasks)",       "✗ Missing", "✗ Missing", "✓ Present",         "Keep Project Planning section; run before any execution tasks"),
        ("Partner enablement",                      "Partial", "Partial (incomplete)", "Partial",   "Formalize partner FAQ + enablement as a required section task"),
        ("Sales enablement milestones",             "Listed, unassigned", "Partial", "✓ Present",  "Two formal milestones: AEs ready, SEs ready — both blocking"),
    ]

    gap.column_dimensions["A"].width = 38
    for col, width in [("B", 20), ("C", 22), ("D", 22), ("E", 42)]:
        gap.column_dimensions[col].width = width

    # header
    gap.merge_cells("A1:E1")
    gc = gap["A1"]
    gc.value = "Gap Analysis — Product Launch Projects P1 / P2 / P3"
    gc.fill = fill(CLR["header_bg"])
    gc.font = font(CLR["header_fg"], bold=True, sz=12)
    gc.alignment = Alignment(horizontal="center", vertical="center")
    gap.row_dimensions[1].height = 24

    for col_idx, h in enumerate(gap_headers, start=1):
        c = gap.cell(row=2, column=col_idx, value=h)
        c.fill = fill(CLR["header_bg"])
        c.font = font(CLR["header_fg"], bold=True)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border()
    gap.row_dimensions[2].height = 24

    for r_idx, row in enumerate(gap_data, start=3):
        alt_row = (r_idx % 2 == 0)
        for col_idx, val in enumerate(row, start=1):
            c = gap.cell(row=r_idx, column=col_idx, value=val)
            if col_idx == 1:
                c.font = Font(bold=True)
            # colour-code P columns
            if col_idx in (2, 3, 4):
                if val.startswith("✓"):
                    c.fill = fill("C6EFCE"); c.font = Font(color="276221")
                elif val.startswith("✗"):
                    c.fill = fill("FFC7CE"); c.font = Font(color="9C0006")
                else:
                    c.fill = fill("FFEB9C"); c.font = Font(color="9C6500")
            elif alt_row and col_idx not in (2, 3, 4):
                c.fill = fill(CLR["alt_row"])
            c.alignment = Alignment(vertical="top", wrap_text=True)
            c.border = border()
        gap.row_dimensions[r_idx].height = 20

    wb.save(path)
    print(f"Saved: {path}")

if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(__file__), "product-launch-template.xlsx")
    make_workbook(out)
