# King's College AI Center — Planning

Planning workspace for a proposed AI Center at King's College, Nepal. The Center aims for institution-wide AI readiness: students who learn *with* AI rather than outsourcing their thinking to it, faculty who can teach and assess well in an AI-enabled environment, responsible governance, practical computing resources, and AI-supported institutional operations.

**Status:** Phase 1 (Discovery and strategic definition), in progress.

## Where to find things

| Need | Go to |
|---|---|
| The current strategy | [MASTER_PLAN.md](MASTER_PLAN.md) |
| What has been decided, and why | [DECISIONS.md](DECISIONS.md) |
| What we have learned about King's so far | [00-project/discovery-log.md](00-project/discovery-log.md) |
| What is still unverified | [00-project/assumptions-register.md](00-project/assumptions-register.md) |
| Sources and literature | [01-evidence/](01-evidence/) |
| Student AI literacy and ethical use | [02-student-readiness/](02-student-readiness/) |
| Faculty AI readiness | [03-faculty-readiness/](03-faculty-readiness/) |
| Assessment redesign and integrity | [04-assessment/](04-assessment/) |
| AI policy and governance | [05-governance/](05-governance/) |
| GPU lab, computing needs | [06-infrastructure/](06-infrastructure/) |
| Free, academic and low-cost AI resources | [07-ai-resources/](07-ai-resources/) |
| Partnerships | [08-partnerships/](08-partnerships/) |
| AI agents and workflow automation | [09-automation/](09-automation/) |
| Phases, budget, KPIs | [10-roadmap/](10-roadmap/) |
| Proposals and presentations | [11-deliverables/](11-deliverables/) |
| Faculty training site (GitHub Pages home page, MkDocs) | pages in [docs/](docs/index.md), slides [docs/slides/index.html](docs/slides/index.html), handout [docs/session-01-handout.pdf](docs/session-01-handout.pdf); plan in [03-faculty-readiness/session-01-workspace-studio.md](03-faculty-readiness/session-01-workspace-studio.md) |
| Administration proposal deck (GitHub Pages: `/planning/`) | [docs/planning/index.html](docs/planning/index.html), PDF handout [docs/planning/AI-resources-Kings-College.pdf](docs/planning/AI-resources-Kings-College.pdf) |
| Visual dashboard (generated, read-only) | [docs/planning/dashboard/index.html](docs/planning/dashboard/index.html) (GitHub Pages: `/planning/dashboard/`). Rebuild with `python3 tools/build_dashboard.py` |
| Baseline input documents | [references/](references/) |

## Plan components

The final plan consists of these components. Each has one home module and a defined output.

| # | Component | Output | Module |
|---|---|---|---|
| 1 | Computing needs mapping | Needs, computing, software, staff, current availability and gap, by level (Bachelor, Master's) and division (Technology, Business) | 06-infrastructure |
| 2 | Minimum GPU lab | Specification, quantity, unit and total cost (GPU, CPU, RAM, storage, network, power and cooling), benefits, minimum work supported, on-premise vs cloud comparison | 06-infrastructure |
| 3 | Low-cost and academic AI resources | Provider comparison (specification, token or hour limits, cost, minimum and mid-level work supported) and education programs (benefit, eligibility, availability from Nepal, cost, how to apply) | 07-ai-resources |
| 4 | Partnerships and resource sharing | Per partner: resources offered, how King's uses them, King's contribution, responsible role, expected outcome | 08-partnerships |
| 5 | Student AI literacy | Learning pathways, competencies, measurement approach | 02-student-readiness |
| 6 | Institutional AI-use policy | Use / use with conditions / do not use, by activity (classroom learning, assignments, group and case work, examinations, research); disclosure rules; international practices and lessons for King's | 05-governance |
| 7 | Assessment redesign | AI-resilient assessment categories, viva and defense, process evidence, rubrics | 04-assessment |
| 8 | Faculty AI readiness | For each teaching step (design, content, group and case work, delivery, evaluation, analytics and reporting): tools, effective use, expected output; competency levels; training program | 03-faculty-readiness |
| 9 | AI agents and workflow automation | Per department: routine tasks, agent workflow, tools, human approval point, institutional benefit | 09-automation |
| 10 | Implementation roadmap | Phases, budget, staffing, KPIs, risks | 10-roadmap |

## Commands

Run `make help` for the list. `make install` once, then `make serve` to preview the training site, `make all` to rebuild the dashboard, PDFs and site. Pushing to `main` publishes the site through GitHub Actions.
