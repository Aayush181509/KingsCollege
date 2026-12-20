---
name: planning-sync
description: >-
  Use this skill when updating planning modules, registers (DECISIONS.md,
  assumptions-register.md, research-register.md), or stakeholder deliverables
  (dashboard, presentation deck, PDF handout) in the King's College AI Center
  planning repo. Ensures single-source-of-truth order, protects
  build_dashboard.py table contracts, and verifies the dashboard rebuild.
---

# Planning Sync & Deliverables Verification

Follow this sequence whenever you add or update planning facts, decisions, assumptions, sources, or deliverables.

## 1. Update Source-of-Truth Files First

Update facts in their single owning module (`02`–`10`) before touching any summary or deliverable:

1. **New sources** -> Add a row (`R-xxx`) to `01-evidence/research-register.md` and cite as `[VERIFIED: R-xxx]`.
2. **Unconfirmed figures/facts** -> Tag `[ASSUMPTION]` and add/update a row (`A-xxx`) in `00-project/assumptions-register.md` (mark `Resolved: ...` once confirmed).
3. **Approved decisions** -> Only after explicit user approval, add a row (`D-xxx`) to `DECISIONS.md` and align `MASTER_PLAN.md` if strategy changed.

## 2. Preserve `tools/build_dashboard.py` Contracts

`tools/build_dashboard.py` exits with an error if any required anchor or table header changes. Before editing these files, keep their exact anchors and leading headers intact:

- **Module `README.md` files (`00-project`..`11-deliverables`)**: Keep the `**Status:** <text>` line (stage parsing checks prefixes `evidence gathered`, `not started`, or keywords `complete`/`approved`).
- **`MASTER_PLAN.md`**: Keep `Last updated: YYYY-MM-DD`, and tables starting with `Phase`, `ID` + `Objective`, and `Stakeholder`.
- **`DECISIONS.md`**: Keep table starting with `ID` + `Decision`.
- **`00-project/assumptions-register.md`**: Keep table starting with `ID` + `Assumption` (column `Status`).
- **`01-evidence/research-register.md`**: Keep table starting with `ID` + `Source`.
- **`01-evidence/literature/ai-learning-and-assessment.md`**: Keep `<!-- dashboard:lit-figures -->` table, `Institution` table, and `## 8. Reference list` / `## 9.` section markers (`full text` / `abstract only` / `landing page` labels).
- **`06-infrastructure/compute-recommendation.md`**: Keep `<!-- dashboard:builds -->`, `<!-- dashboard:recurring -->`, `<!-- dashboard:gpu-prices -->`, `<!-- dashboard:breakeven -->`, `<!-- dashboard:vram -->`, and `<!-- dashboard:gpu-capacity -->` tables and headers.
- **`07-ai-resources/llm-api-options.md`**: Keep `<!-- dashboard:api-cost -->` table and headers.
- **`07-ai-resources/application-pipeline.md`**: Keep tables `#` + `Prerequisite`, `Priority` + `Program`, and `Program` + `Reason`.
- **`07-ai-resources/academic-programs.md`**: Keep table `Program` + `Nepal eligible?`.
- **`08-partnerships/partner-candidates.md`**: Keep table `Partner` + `Category`.

## 3. Rebuild and Verify the Dashboard

Run from the repository root after any Markdown edit:

```bash
python3 tools/build_dashboard.py
```

Verify:
- Command exits with code `0` and prints updated counts for decisions, assumptions, sources, programs, and partners.
- `docs/planning/dashboard/index.html` was regenerated (never edit it manually).

## 4. Sync Stakeholder Presentation & PDF (When Applicable)

If changes affect content shown on the stakeholder slides (`docs/planning/index.html`):

1. Update the affected slides in `docs/planning/index.html` strictly from the updated module facts.
2. Re-export `docs/planning/AI-resources-Kings-College.pdf` (or remind the user to re-export if no headless PDF/browser step is run) so the GitHub Pages handout matches `docs/planning/index.html`.
