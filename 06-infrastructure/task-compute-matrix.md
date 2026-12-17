# Task-to-Compute Matrix

*Status: draft for the stakeholder presentation, 2026-12-14. GPU memory figures are approximate: settings (resolution, batch size, quantization, context length) change them a lot. Costs and builds are from [compute-recommendation.md](compute-recommendation.md) (D-009).*

What each kind of AI work needs, and where it should run under the approved hybrid model.

| Task | Typical users | GPU memory needed | Runs on | Source |
|---|---|---|---|---|
| AI assistant for writing, research and study | All students and staff | None | Gemini for Education and NotebookLM (if King's Workspace is an Education edition, A-007) | R-008 |
| Coding assistant | Technology students | None | GitHub Copilot Student (free) | R-008 |
| Coursework ML and data analysis | Technology and analytics students | None or under 16 GB | Lab PCs; Colab and Kaggle free tiers | R-006 |
| LLM-powered app (chatbot, RAG) | About 100 projects a year | None (API) | Shared OpenRouter API pool (~$5/project; Nemotron, Qwen, Haiku, GPT-nano; Kimi K3/Sonnet demo-capped); local Nemotron endpoint | R-007 |
| Deep learning training (CNNs, transformers) | About 30 projects a year | 8–24 GB | Kaggle, rented L4 GPUs ($0.33–0.44/h), Tier 1 24 GB node + off-hours 4090 | R-005, R-006 |
| Image generation (diffusion, SDXL) | Design, marketing, AI students | About 8–12 GB | Tier 1 24 GB workstation / off-hours 4090 | R-019 |
| Diffusion fine-tuning (SDXL LoRA) | AI and design projects | About 13–16 GB | Tier 1 24 GB workstation or rented GPU | R-019 |
| LLM fine-tuning, QLoRA 7B–14B | MSAI, BSCS-AI capstones | 6–9 GB minimum; 24 GB comfortable | Tier 1 24 GB for 7B–14B QLoRA; rented or Tier 2 A100 80 GB for larger runs | R-005 |
| LLM fine-tuning, 16-bit LoRA 14B | MSAI research | 33–48 GB | Rented A100; Tier 2 A100 80 GB or Tier 3 PRO 6000 96 GB | R-005 |
| College-wide local LLM (8B or **Nemotron 3 Nano 30B-A3B** Q4), up to 60–70 users | Students and staff | 16–24 GB (8B / tight Nano) · 32–80 GB (comfortable multi-user) | Tier 1 24 GB + off-hours 4090 (~15–25 users each on 8B); Tier 2 step-down 32–48 GB (~35–60 users on Nano Q4); Tier 2 **A100 80 GB** / Tier 3 **PRO 6000 96 GB** (60–100+ users, MIG-isolated) | R-005, R-021 |
| Large local models (**Nemotron 3 Super 120B-A12B** Q4, 70B Q4/Q8) | Research, heavy campus agents | 48–87 GB | Tier 2 **A100 80 GB** (Q4, ~5–15 users) or Tier 3 **RTX PRO 6000 96 GB** / **H200 NVL 141 GB** (~15–50+ users) | R-005 |
| Frontier MoE (**Nemotron 3 Ultra 550B-A55B**) | Frontier reasoning / demos | Multi-node NVFP4 | OpenRouter API (cannot fit on a single campus server GPU) | R-005, R-007 |
| Workflow automation (n8n) | Administration departments | None: CPU server, 2–4 cores, 4–8 GB RAM | Existing King's servers; AI steps call the local model or API pool | R-020 |

## Notes

- **Sizing target for the college-wide local LLM: 60–70 students using it at the same time** [ESTIMATE: user], not the whole student body. Users in a chat session send requests intermittently, so 60–70 active users usually means far fewer requests generating at the same instant. Published tests on a 16 GB card handle roughly 8–16 simultaneous requests for an 8B model [R-021]. Build A may therefore carry one lab or class session, but not reliably the full 60–70 at peak. Confirm with a load test on Build A (vLLM's benchmark tool at 10, 20, 40 and 70 simulated users) before deciding on Build B [ASSUMPTION].
- **Automation needs no GPU.** It runs on a modest CPU server King's already manages. Only the AI steps inside a workflow (drafting, summarizing) call a model.
- **Data that must stay on campus** (student records, research data, security logs) goes to the local model, never to free external tiers.
