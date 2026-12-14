# Compute Recommendation — Requirements, Options and Costs

*Status: recommendation approved as D-009 (2026-12-10). Checked 2026-12. Exchange rate: NPR 148.4 per USD (Nepal Rastra Bank, 2026-12-10).*

This note combines three research notes into one recommendation:

- [onprem-gpu-options.md](onprem-gpu-options.md): buying GPU hardware for campus
- [cloud-gpu-options.md](cloud-gpu-options.md): renting cloud GPUs, free tiers, academic credits
- [../07-ai-resources/llm-api-options.md](../07-ai-resources/llm-api-options.md): pay-per-use LLM APIs and a shared credit pool

Detailed prices and sources live in those notes. Figures here are rounded summaries of them.

## 1. What we need to support

Demand from discovery Round 06 [ESTIMATE: user]:

| Workload | Volume per year | What it needs | GPU memory (VRAM) needed |
|---|---|---|---|
| Web apps calling LLM APIs | ~100 projects | API credits; no GPU | none |
| Coursework ML | Several courses | Free notebooks (Colab, Kaggle) are already adequate | 8–16 GB |
| Deep learning projects | ~30 projects | GPU hours | 8–24 GB |
| LLM fine-tuning (QLoRA/LoRA, 7B–14B models) | Planned; number unknown | GPU hours with more memory | 6–9 GB (QLoRA); 19–33 GB (16-bit LoRA) |
| Running open models locally (7B–70B) | Planned | Always-on GPU | 8–16 GB (7–14B); 24–40 GB (32B); 48–80 GB (70B) |
| MSAI and faculty research | Goal; not yet active | Mix of the above | varies |

**Key point:** most projects need API credits, not GPUs. GPU hardware matters mainly for deep learning, fine-tuning and hosting models locally.

## 2. The three ways to get compute

| | Free tiers | Cloud GPU rental | Pay-per-use APIs | Own hardware |
|---|---|---|---|---|
| Examples | Kaggle (2×T4, ~30 h/week, UNVERIFIED), Colab free, Lightning AI, Modal Starter | RunPod, Vast.ai, Jarvislabs; big clouds cost 2–3× more | OpenRouter gateway to Claude Haiku, GPT small models, Gemini Flash-Lite, DeepSeek, Qwen | GPU workstation on campus |
| Typical cost | $0 | L4 ~$0.33–0.44/h; A100 80 GB ~$0.73–1.49/h | ~$1–10 per typical student project on cheap models | Upfront purchase plus electricity and maintenance |
| Strengths | Free; already in use | Cheapest at our volume; any GPU size; no upkeep | Cheapest for app projects; no hardware | Always on; no payment-card limits; data stays on campus; hands-on infrastructure learning |
| Weaknesses | Quotas, timeouts, no guarantees | Needs international payment; usage must be supervised | Needs international payment; data privacy rules | Very high late-2026 prices; one machine causes queues; upkeep falls to a small team |

## 3. Costs at our volume

### Recurring, per year

| Item | Estimate | Basis |
|---|---|---|
| Cloud GPU for ~30 deep learning projects | ~$400 (range $200–530) | ~900 GPU-hours at RunPod L4 $0.44/h |
| Cloud GPU for MSAI fine-tuning | ~$600 | ~500 A100-hours at $1.19/h (assumed 10 projects × 50 h) |
| Shared API credit pool, ~100 projects | ~$1,050–1,200 | $5 default cap per project, $10 top-up, a few $25 demo caps, plus 5.5% gateway fee |
| **Total recurring** | **~$2,200–2,400 (≈ NPR 3.3–3.6 lakh)** | |

### One-time, if we buy hardware (landed in Nepal)

Landed cost is estimated at about 1.19 × the US price: 5% customs duty, 13% VAT, plus freight. The duty rate is UNVERIFIED against the official 2083/84 tariff.

| Build | Key parts | US price | Landed in Nepal | What it can do |
|---|---|---|---|---|
| **A — Entry workstation** | RTX 5070 Ti 16 GB, Ryzen 9 9950X, 64 GB RAM, 6 TB NVMe, 3 kVA online UPS | ~$5,000–5,500 | **~$6,000–6,500 (≈ NPR 9–10 lakh)** | Course deep learning; QLoRA up to 14B; running 7–14B models for student apps; 1–2 heavy users at a time |
| **B — Full workstation** | RTX PRO 6000 Max-Q 96 GB, 128 GB RAM, 10 TB NVMe, 10 GbE, 3 kVA UPS | ~$22,000 | **~$26,000 (≈ NPR 39 lakh)** | Every listed workload, including 70B models; split into 4 isolated GPU slices; shared model server for 30+ apps |
| **C — Multi-GPU server** | 4 × RTX PRO 6000 | ~$100,000–130,000 | — | Research-scale; defer to 2027/28, when memory prices are forecast to ease |

Running cost for Build B is about $800–1,300 per year, of which electricity is about $310. Build A costs less to run.

## 4. Buy or rent?

- **On cost alone, renting wins at our volume.** Buying pays off only when one GPU is busy about 3,250–6,300 hours a year, roughly 40–70% of the time. The research estimates current demand at about 1,400 GPU-hours a year.
- **The demand estimate is uncertain.** The hardware note estimates higher use, about 40–50% of a Build B, because it also counts lab sessions and an always-on model server. The true number is unknown until we measure it.
- **Hardware prices are unusually high.** An AI-driven memory shortage has pushed GPU and RAM prices 2–3× above 2025 levels. For example, the RTX 5090 sells for about $6,400–6,800 against a $1,999 list price.
- **Nepal payment limits are a real constraint.** International spending runs on dollar cards (about $500 a year for individuals). Banks can issue an IT prepaid card with a $3,000 yearly limit; whether this applies per institution is UNVERIFIED. Our recurring cloud-plus-API estimate (~$2,400) fits under $3,000, but with little room to spare. Owning hardware is not affected by these card limits.
- **Non-cost reasons to own a modest machine:** always-on local models for teaching; data that must stay on campus; independence from card limits; and practical infrastructure experience for interns and MSAI students.

## 5. Recommendation

**Hybrid: rent and use APIs for most needs, and buy one modest workstation now.** This sits within the Tier 2 approach (D-007) without committing NPR 39 lakh before demand is proven.

1. **Free tiers first** for coursework: Kaggle as the default, Colab free as backup, and Lightning AI and Modal free accounts for projects.
2. **A shared API credit pool** for ~100 projects a year (~$1,200):
   - One OpenRouter organization account, with one key per project, each with a spending cap.
   - Cheap models by default; stronger models only for final demos.
   - No personal data sent to free tiers. Chinese-hosted models used only for non-sensitive work.
3. **One prepaid cloud GPU account** (RunPod as primary; Jarvislabs or Vast.ai as backup), ~$1,000 a year:
   - Funded through the college's IT prepaid card. No crypto, which is illegal in Nepal.
4. **Buy Build A, the entry workstation** (≈ NPR 9–10 lakh landed):
   - Used for lab teaching and a local model server for 7–14B models.
   - Used for privacy-sensitive work and as a hands-on system for interns.
   - Usage logged from day one.
5. **Apply for academic credits:** AWS Cloud Credit for Research (open to Nepal), Modal academic credits (up to $10k), Azure for Students ($100 per student), and the GitHub Student Developer Pack.
6. **Upgrade to Build B when any of these triggers is met:**
   - Logged GPU demand passes about 3,000 GPU-hours a year.
   - LLM projects need models above 14B regularly.
   - Card limits block cloud spending.
   - Workstation GPU prices fall back toward launch levels.

**Year-1 estimate for this recommendation:** about NPR 9–10 lakh one-time, plus about NPR 3.5 lakh recurring. Interns and staff are not included; they are costed in `10-roadmap`.

## 5a. Existing RTX 4090 and the GPU access portal

- **King's already has one RTX 4090 (24 GB),** but it is shared with video editing and other non-academic work [ESTIMATE: user]. It cannot guarantee GPU time for coursework, projects or a campus AI model, so a dedicated academic machine (Build A) is still needed (D-010).
- **GPU access portal.** The dedicated machine is shared through one portal, built from open-source software (no licence cost), as described in [onprem-gpu-options.md](onprem-gpu-options.md) §6:
  - **JupyterHub** for browser notebooks, each student in their own container with CPU and RAM limits, signing in with the college Google account.
  - **A job queue (Slurm)** for training and fine-tuning runs, with per-student GPU-hour quotas and time limits so deadline peaks stay fair.
  - **A shared model endpoint (vLLM or Ollama)** that serves the campus AI model to student apps through an OpenAI-compatible API.
  - **Booking and usage logs,** which also produce the evidence for the Build B triggers in §5.
- **Option, not decided:** the 4090 could join the portal as a second GPU outside video-editing hours (for example, nights and weekends), if its owners agree.

## 6. Before any purchase

- Get written quotes from at least two Nepali importers or system integrators.
- Get a customs agent's ruling on the HS code and duty under the 2083/84 tariff, including any education-sector exemption.
- Confirm with the bank how the IT prepaid card works for the college: limit, per-institution eligibility, and acceptance by RunPod and OpenRouter. Test with a $10 deposit.
- Confirm the college's electricity (NEA) tariff category and the server room's power and cooling.
- Re-check all prices; they are moving weekly.

## Appendix — Figures for the dashboard

Numeric extracts of the figures above and in the linked research notes, kept here so the dashboard (`tools/build_dashboard.py`) can chart them. If a figure changes, update the section above and this appendix together.

<!-- dashboard:builds -->
| Build | US low (USD) | US high (USD) | Landed low (USD) | Landed high (USD) |
|---|---|---|---|---|
| A — Entry (RTX 5070 Ti 16 GB) | 5000 | 5500 | 6000 | 6500 |
| B — Full (RTX PRO 6000 96 GB) | 20000 | 25000 | 23800 | 29750 |
| C — Server (4 × RTX PRO 6000) | 100000 | 130000 | 119000 | 154700 |

Build B and C landed ranges apply the 1.19 planning multiplier to the US range (UNVERIFIED duty rate).

<!-- dashboard:recurring -->
| Item | Low (USD) | High (USD) |
|---|---|---|
| Cloud GPU, deep learning projects | 200 | 530 |
| Cloud GPU, MSAI fine-tuning | 600 | 600 |
| Shared API credit pool | 1050 | 1200 |

<!-- dashboard:gpu-prices -->
| Provider | GPU class | USD per hour |
|---|---|---|
| Vast.ai (median) | L4 | 0.33 |
| RunPod Community | L4 | 0.44 |
| Jarvislabs | L4 | 0.44 |
| Modal | L4 | 0.74 |
| GCP | L4 | 0.71 |
| AWS | L4 | 0.81 |
| Vast.ai (median) | A100 80 GB | 0.84 |
| RunPod Community | A100 80 GB | 1.19 |
| Jarvislabs | A100 80 GB | 1.49 |
| Modal | A100 80 GB | 2.69 |
| Lambda | A100 80 GB | 3.19 |
| Azure | A100 80 GB | 3.67 |

<!-- dashboard:breakeven -->
| Scenario | GPU-hours per year to break even |
|---|---|
| $3,000 used RTX 3090 build vs RunPod L4 | 3250 |
| $3,000 build vs A6000-class rental | 4480 |
| $5,000 build vs RunPod L4 | 5420 |
| $10,000 RTX 5090 build vs RunPod A100 | 3770 |
| $10,000 RTX 5090 build vs Vast A100 median | 6280 |
| Projected demand (estimate) | 1400 |

<!-- dashboard:vram -->
| Workload | Minimum GB | Comfortable GB |
|---|---|---|
| Course CNNs and transformers | 8 | 16 |
| QLoRA fine-tuning 7B | 6 | 24 |
| QLoRA fine-tuning 14B | 9 | 24 |
| LoRA 16-bit 14B | 33 | 48 |
| Inference 7B–14B | 8 | 24 |
| Inference 32B (4-bit) | 24 | 32 |
| Inference 70B (4-bit) | 48 | 64 |
| RAG stack | 16 | 32 |

<!-- dashboard:gpu-capacity -->
| GPU | VRAM GB |
|---|---|
| RTX 5070 Ti (Build A) | 16 |
| RTX 5090 | 32 |
| RTX PRO 6000 (Build B) | 96 |

