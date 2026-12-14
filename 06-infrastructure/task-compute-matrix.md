# Task-to-Compute Matrix

*Status: draft for the stakeholder presentation, 2026-12-14. GPU memory figures are approximate: settings (resolution, batch size, quantization, context length) change them a lot. Costs and builds are from [compute-recommendation.md](compute-recommendation.md) (D-009).*

What each kind of AI work needs, and where it should run under the approved hybrid model.

| Task | Typical users | GPU memory needed | Runs on | Source |
|---|---|---|---|---|
| AI assistant for writing, research and study | All students and staff | None | Gemini for Education and NotebookLM (if King's Workspace is an Education edition, A-007) | R-008 |
| Coding assistant | Technology students | None | GitHub Copilot Student (free) | R-008 |
| Coursework ML and data analysis | Technology and analytics students | None or under 16 GB | Lab PCs; Colab and Kaggle free tiers | R-006 |
| LLM-powered app (chatbot, RAG) | About 100 projects a year | None (API) | Shared API credit pool, about $5 per project; local model server | R-007 |
| Deep learning training (CNNs, transformers) | About 30 projects a year | 8–24 GB | Kaggle, then rented L4 GPUs ($0.33–0.44/h), then Build A | R-005, R-006 |
| Image generation (diffusion, SDXL) | Design, marketing, AI students | About 8–12 GB | Build A (16 GB) | R-019 |
| Diffusion fine-tuning (SDXL LoRA) | AI and design projects | About 13–16 GB | Build A (tight) or rented GPU | R-019 |
| LLM fine-tuning, QLoRA 7B–14B | MSAI, BSCS-AI capstones | 6–9 GB minimum; 24 GB comfortable | Build A for 7B; rented A100 for 14B and larger | R-005 |
| LLM fine-tuning, 16-bit LoRA 14B | MSAI research | 33–48 GB | Rented A100; Build B | R-005 |
| College-wide local LLM (8B model, 4-bit), 60–70 users at once | Students and staff | About 16 GB per server | Pilot on Build A (one class or lab at a time); Build B if the load test shows Build A cannot hold 60–70 users | R-005, R-021 |
| Large local models (70B) | Research | 48–64 GB | Build B only | R-005 |
| Workflow automation (n8n) | Administration departments | None: CPU server, 2–4 cores, 4–8 GB RAM | Existing King's servers; AI steps call the local model or API pool | R-020 |

## Notes

- **Sizing target for the college-wide local LLM: 60–70 students using it at the same time** [ESTIMATE: user], not all 1,500. Users in a chat session send requests intermittently, so 60–70 active users usually means far fewer requests generating at the same instant. Published tests on a 16 GB card handle roughly 8–16 simultaneous requests for an 8B model [R-021]. Build A may therefore carry one lab or class session, but not reliably the full 60–70 at peak. Confirm with a load test on Build A (vLLM's benchmark tool at 10, 20, 40 and 70 simulated users) before deciding on Build B [ASSUMPTION].
- **Automation needs no GPU.** It runs on a modest CPU server King's already manages. Only the AI steps inside a workflow (drafting, summarizing) call a model.
- **Data that must stay on campus** (student records, research data, security logs) goes to the local model, never to free external tiers.
