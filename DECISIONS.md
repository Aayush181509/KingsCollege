# Decision Log

Decisions are recorded only after the user approves them. Proposed items stay in the relevant module until approved.

| ID | Date | Decision | Rationale | Source |
|---|---|---|---|---|
| D-001 | 2026-12 | The Center's mandate is hybrid: academic teaching and research, plus institution-wide transformation. | The problems span students, faculty, operations and infrastructure; a technical lab alone would not address them. | Discovery with user (ChatGPT session) |
| D-002 | 2026-12 | The primary audience for the initial proposal is college leadership. | Leadership must sponsor, fund and approve; the initiative is not yet formally approved. | Discovery with user |
| D-003 | 2026-12 | The investment approach is phased: start small and scale. | Avoid buying hardware before actual academic and research demand is known. | Discovery with user |
| D-004 | 2026-12 | The initial scope covers student readiness, faculty readiness, assessment transformation, automation and agents, research and innovation, and infrastructure. | The user selected all areas. | Discovery with user |
| D-005 | 2026-12-10 | Adopt the modular repository structure (modules 00–11) with the conventions in CLAUDE.md. Structure may change as work progresses. | Single source of truth, one home per fact, deliverables derived from modules. | User approval in Claude Code session |
| D-006 | 2026-12-10 | Computing resources start with a minimal baseline sized to known demand, then scale up as LLM, research and Master's workloads grow. | LLM project numbers and research workloads are not yet known; avoids over-buying while keeping a clear growth path. | User, discovery Round 06 |
| D-007 | 2026-12-10 | Start at Tier 2 (Tier 1 free resources plus interns, paid cloud GPU time and one GPU workstation); expand by use case; actively pursue free academic programs and partnerships. | Balances visible capability with low risk; no fixed budget yet; aligns with D-003 and D-006. | User, discovery Round 07 |
| D-008 | 2026-12-10 | Approve Phase 1 outputs: problem definition, objectives O1–O7, success indicators (targets after baseline), stakeholders, constraints. | Discovery Rounds 01–07 complete. | User approval |
| D-009 | 2026-12-10 | Compute model: hybrid. Free tiers for coursework; a shared API credit pool (OpenRouter, per-project capped keys); one prepaid cloud GPU account (RunPod primary); buy Build A entry workstation (RTX 5070 Ti 16 GB, ≈ NPR 9–10 lakh landed); apply for academic credits. Upgrade to Build B when defined triggers are met. | Renting is 2–4× cheaper at current volume; hardware prices are inflated in late 2026; a modest on-campus machine covers teaching, privacy and card-limit risks. See `06-infrastructure/compute-recommendation.md`. | User approval |
| D-010 | 2026-12-14 | The college needs dedicated academic GPU compute (Build A under D-009), shared with students and faculty through a GPU access portal. The existing RTX 4090 stays dual-use for video editing. | The 4090 is shared with non-academic work, so it cannot guarantee access for coursework, projects or the campus AI model. | User, discovery Round 08 |
