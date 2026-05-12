# Handover: Product Launch Analysis — Session Context

## What Was Built

A three-file deliverable analyzing three HiveMQ Asana product launch projects and producing a
reusable best-practice launch template.

### Files (in `shankmq/claude-code-best-practice`, branch `claude/analyze-product-launches-UYxBl`, folder `project-plan-analysis/`)

| File | Purpose |
|---|---|
| `CLAUDE.md` | Repo init file — auto-loaded by Claude Code; contains Asana IDs, key findings, team context |
| `product-launch-analysis.md` | One-page retrospective: what worked, gaps, 8 proposals (P1–P8) |
| `generate_template.py` | Python script (openpyxl) that builds the Excel template from scratch |

The `.xlsx` file is NOT in git — it's a build artifact. Run:
```bash
pip install openpyxl
python3 generate_template.py
# outputs: launch-best-practice-template.xlsx
```

---

## Source Asana Projects (HiveMQ workspace, GID `1124591910595627`)

| Project | Asana ID | Completion | Notes |
|---|---|---|---|
| Project Blue Launch | `1208692454584310` | 73% (48 tasks) | Benchmark — best execution |
| Pulse GA – Promotions Plan | `1210820138779161` | 25% (76 tasks) | Marketing-only silo |
| Pulse GA – Consolidated Plan | `1210899402758166` | 41% (80 tasks) | Most structured, lowest completion |

To re-fetch: use `mcp__292a2df3-eb19-4119-868e-ed8877eba462__get_tasks` with
`opt_fields=name,completed,assignee,due_on,memberships.section.name,custom_fields`.
Results are large — parse with `jq`.

---

## Key Findings (one-liner each)

- **Universal gap**: zero named DRIs across all 204 tasks in all three projects
- **Blue Launch won** on execution (73%) because it had the fewest tasks (48) and 7 functional sections
- **Consolidated Plan** had the most mature constructs (DoD Status, Go/No-Go gate, 3-track SHIP/ENABLE/LAUNCH) but lowest execution due to over-scoping
- **Partner/influencer tasks** never closed in any launch — structural, not accidental

### 8 Proposals
- P1 — One project (no separate marketing vs. consolidated plans)
- P2 — Every task must have a DRI before kickoff
- P3 — Success Metrics section with KPI tasks
- P4 — Standardize 8-section structure
- P5 — Simplify status to 4 values (Not Started / On Track / Delayed / Done)
- P6 — Partner tasks ≥T−8 weeks; influencer tasks ≥T−6 weeks
- P7 — DoD Status on every task (not just product tasks)
- P8 — Post-launch cadence (T+1 through T+60) planned before launch

---

## Pending Task: Move Files to `shankMQ/project-plan-analysis`

The user created `https://github.com/shankMQ/project-plan-analysis` as the permanent home.
The MCP session was restricted to `shankmq/claude-code-best-practice` so direct push failed.

**Options to complete the transfer:**
1. **GitHub web UI**: view each file on the source branch → copy raw content → create file in `project-plan-analysis`
2. **Local git**: clone the source branch, then push to the destination repo
3. **Update MCP session**: if the next session allows `shankMQ/project-plan-analysis`, re-push directly

The `generate_template.py` output (the `.xlsx`) must be generated locally — it's a binary file
and cannot be pushed via the GitHub MCP text API regardless.

---

## MCP Tools Available in This Workspace

- **Asana**: `mcp__292a2df3-eb19-4119-868e-ed8877eba462__*` — get_project, get_tasks, create_tasks, update_tasks
- **GitHub**: `mcp__github__*` — restricted to `shankmq/claude-code-best-practice` in prior session
- **Slack**: `mcp__2793cc84-9f16-4d62-9c76-5465758be4df__*`

---

## Team Context

- **Workspace**: hivemq.com (Asana GID `1124591910595627`)
- **Team GID**: `1203401135889659`
- **Key people**: Jake English (PMM), Anadelia Fadeev (PMM), Magnus McCune (PMM/Program),
  Jayashree Hegde, Michael Colianna, Kudzai Manditereza, Agustin Maccarini
- **Workstreams**: PMM, Comms, Content Marketing, Demand Gen, Website, Community, Partner,
  Enablement, RevOps, Product, Legal, CS
