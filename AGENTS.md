# King's College AI Center — Planning Project

This repository holds the planning, research, and documentation for a proposed AI Center at King's College, Nepal (affiliated with Westcliff University). The work is led by a faculty member teaching AI, Data, and Statistics; the primary audience for the proposal is college leadership.

## Repository Structure & Authority

- `MASTER_PLAN.md` is the authoritative strategy. If another file contradicts it, `MASTER_PLAN.md` wins until a recorded decision changes it.
- `DECISIONS.md` records decisions. **Only the user makes decisions.** Draft options and recommendations in modules, and record a decision in `DECISIONS.md` only after explicit user approval.
- `00-project/` holds `discovery-log.md` and `assumptions-register.md`.
- `01-evidence/research-register.md` lists every source with an ID (`R-001`, `R-002`, ...).
- Modules `02` to `10` each own one topic; each module's `README.md` states its scope, key questions, and `**Status:**`.
- `11-deliverables/` and `docs/` hold proposals, presentations, and the generated dashboard. Deliverables only summarize modules—never introduce new facts, numbers, or policies directly in deliverables.
- `references/` holds baseline input documents, kept unchanged. Use them as background only; never cite or name them in project documents.

## Working Rules

1. **Work one step at a time.** Do not bulk-generate documents. Ask before creating new files beyond what the current step needs.
2. **No empty scaffolding.** Create a file only when it has real content. A new module starts with its `README.md` only.
3. **One home per fact.** Each fact, number, or policy lives in exactly one module file. Other files link to it rather than restating it.
4. **Tag every claim:**
   - `[VERIFIED: R-xxx]`: supported by a source in `01-evidence/research-register.md`
   - `[ESTIMATE: user]`: an approximate figure supplied by the user
   - `[ASSUMPTION]`: unconfirmed; must also be logged in `00-project/assumptions-register.md`
5. **Date anything volatile.** Prices, free tiers, credits, eligibility rules, and hardware costs must carry a `checked YYYY-MM` date and a source. Never state prices or eligibility from memory; verify them first.
6. **Context is Nepal.** Verify geographic availability, international payment/card constraints, NPR costs, import duties, and local power and connectivity before recommending any resource.
7. **Privacy — roles only.** Refer to people by role (e.g., "Academic Director") unless the user explicitly supplies names for a specific document.
8. **Evidence over opinion.** Ground recommendations in registered literature, benchmarks, or discovery findings.
9. **Assessment before detection.** Favor assessment redesign over AI-detection software; do not recommend detectors as a primary control.
10. **Protect generated and paired deliverables.**
    - Never edit `docs/planning/dashboard/index.html` by hand; regenerate it with `python3 tools/build_dashboard.py` after any change to tracked Markdown files.
    - Do not rename `<!-- dashboard:name -->` anchors or table column headers parsed by `tools/build_dashboard.py`.
    - When module facts shown in the stakeholder deck (`docs/planning/index.html`) change, update the module first, then update `docs/planning/index.html` and note/re-export `docs/planning/AI-resources-Kings-College.pdf`.
