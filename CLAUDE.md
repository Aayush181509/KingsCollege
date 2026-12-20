# King's College AI Center — Planning Project

This repository holds the planning, research and documentation for a proposed AI Center at King's College, Nepal (affiliated with Westcliff University). The work is led by a faculty member who teaches AI, Data and Statistics courses. The primary audience for the eventual proposal is college leadership.

## How this project is organized

- `MASTER_PLAN.md` is the authoritative strategy. If any other file contradicts it, the master plan wins until a decision changes it.
- `DECISIONS.md` records decisions. Only the user makes decisions. Claude drafts options and recommendations, and records a decision only after the user approves it.
- `00-project/` holds the discovery log and the assumptions register.
- `01-evidence/research-register.md` lists every source, each with an ID (R-001, R-002, ...).
- Modules `02` to `10` each own one topic. Each module's `README.md` states its scope, key questions and status.
- `11-deliverables/` holds proposals, presentations and the consolidated plan. Deliverables summarize the modules. They never introduce new facts, numbers or policies.
- `references/` holds baseline input documents, kept unchanged. Use them as background; do not cite or name them in project documents.

## Working rules

1. **Work one step at a time.** Do not bulk-generate documents. Ask before creating new files beyond what the current step needs.
2. **No empty scaffolding.** Create a file only when it has real content. A module starts with its README only.
3. **One home per fact.** Each fact, number or policy lives in exactly one module file. Other files link to it rather than restating it.
4. **Tag every claim:**
   - `[VERIFIED: R-xxx]`: supported by a source in the research register
   - `[ESTIMATE: user]`: an approximate figure from the user
   - `[ASSUMPTION]`: not yet confirmed; must also appear in `00-project/assumptions-register.md`
5. **Date anything volatile.** Prices, free tiers, credits, eligibility rules and hardware costs carry a "checked YYYY-MM" date and a source. Never state a price from memory; look it up.
6. **Context is Nepal.** Check geographic availability, payment methods (international cards), currency (NPR) and local power and connectivity before recommending any resource.
7. **No real-person details beyond roles.** Refer to people by role (e.g., "Academic Director") unless the user supplies names for a specific document.
8. **Evidence over opinion.** Recommendations cite the literature, benchmarks or discovery findings they rest on.
9. **Assessment before detection.** The project favors assessment redesign over AI-detection software. Do not recommend detectors as a primary control.
10. **Rebuild the dashboard after changes.** `docs/planning/dashboard/index.html` (served by GitHub Pages at /planning/dashboard/) is generated from the Markdown by `tools/build_dashboard.py`. Never edit it by hand. The administration proposal deck is `docs/planning/index.html` (GitHub Pages: /planning/). The GitHub Pages site is built with MkDocs (`mkdocs.yml`, source in `docs/`) by `.github/workflows/docs.yml`. Its home page is the faculty training site (`docs/index.md` and one folder per session, `docs/session-*/`), with the session slides at `docs/slides/index.html`; `docs/planning/` is copied through unchanged. Tables marked `<!-- dashboard:name -->` feed the charts; keep their column headers unchanged.
