# CLAUDE.md — project-plan-analysis

## What This Repo Is

Retrospective analysis of HiveMQ product launch projects, produced by a VP of Product Marketing
to overhaul the product launch process. Contains:

1. **`product-launch-analysis.md`** — One-page findings document covering what worked, what was
   missing, and 8 proposals to close gaps. Based on analysis of three Asana launch projects.

2. **`launch-best-practice-template.xlsx`** — Excel best-practice template with 3 tabs:
   - **Launch Plan Template**: 100+ tasks across 10 canonical sections, with dropdown validation
     for Status, DoD Status, Workstream, and Category fields.
   - **Field Reference**: Allowed values for all dropdown fields + enforcement rules.
   - **KPI Tracker**: 20 pre-built launch metrics with T+30 and T+90 actuals columns.

3. **`generate_template.py`** — Python script (requires `openpyxl`) that regenerates the Excel
   file from scratch. Edit this to modify the template; then re-run to rebuild the xlsx.

---

## Source Data

The analysis was drawn from three Asana projects in the HiveMQ workspace (`hivemq.com`):

| Project | Asana ID | Role |
|---|---|---|
| Project Blue Launch | `1208692454584310` | Benchmark — best execution (73% completion) |
| Pulse GA – Promotions Plan | `1210820138779161` | Marketing-only silo (25% completion) |
| Pulse GA – Consolidated Plan | `1210899402758166` | Most structured, lowest completion (41%) |

To re-fetch data from Asana, use the Asana MCP tools (`mcp__292a2df3-eb19-4119-868e-ed8877eba462__*`)
with `get_project` and `get_tasks` against these project IDs.

---

## Key Findings (Summary)

**What worked (from Project Blue Launch):**
- 7 cross-functional sections → clear GTM ownership per team
- Lean task count (48) → 73% execution rate
- Ops & Enablement as a first-class section (SDR cadences, lead flow, reporting)
- Retro and dashboard tasks built into the plan

**What was missing (across all three):**
- No named DRI per task — assignee field empty on nearly all 204 tasks
- No launch KPIs or success metrics defined anywhere
- Siloed plans (two separate Asana projects for one launch) created duplicate tasks
- Partner and influencer tracks consistently incomplete across every launch
- No post-launch content calendar (weeks 2–8)
- No Definition of Done on marketing tasks (only Consolidated Plan had DoD Status)

**8 proposals to close gaps:**
P1 — One project always (Ship / Enable / Launch tracks)
P2 — Every task must have a DRI before kickoff
P3 — Add a Success Metrics section with KPI tasks
P4 — Standardize 8-section structure (from Blue Launch + additions)
P5 — Simplify status to 4 values (Not Started / On Track / Delayed / Done)
P6 — Partner/influencer deadlines enforced at T−8 and T−6 weeks respectively
P7 — DoD Status on every task, not just product tasks
P8 — Post-launch cadence section is mandatory (T+1 through T+60)

---

## How to Regenerate the Excel Template

```bash
pip install openpyxl       # if not already installed
python3 generate_template.py
# outputs: launch-best-practice-template.xlsx
```

Edit `generate_template.py` to add sections, tasks, or dropdown values. The `TASKS` list drives
all rows; section headers are entries where `task` is `None`.

---

## How to Extend the Analysis

To pull fresh Asana data:
1. Use `mcp__292a2df3-eb19-4119-868e-ed8877eba462__get_tasks` with `project=<ID>` and
   `opt_fields=name,completed,assignee,due_on,memberships.section.name,custom_fields`
2. Parse with `jq -r '.data[] | {name,completed,section: (.memberships[0].section.name)}'`
3. Results may be large — they will be saved to a tool-results file; use `jq` to query it

To add a new launch for comparison, append a new column to the Project Profiles and Summary
Scorecard tables in `product-launch-analysis.md`.

---

## Team & Workspace Context

- **Workspace**: hivemq.com (Asana GID `1124591910595627`)
- **Team**: HiveMQ (GID `1203401135889659`)
- **Key people**: Jake English (PMM), Anadelia Fadeev (PMM), Magnus McCune (PMM/Program),
  Jayashree Hegde, Michael Colianna, Kudzai Manditereza, Agustin Maccarini
- **Workstream tags used**: PMM, Comms, Content Marketing, Demand Gen, Website, Community,
  Partner, Enablement, RevOps, Product, Legal, CS
