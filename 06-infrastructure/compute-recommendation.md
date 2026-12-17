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

## 2. The four separate infrastructure and API layers

Keep **physical GPU**, **CPU VPS**, **cloud GPU**, and **agentic API keys** operationally separate so GPU training crashes or queues never disrupt web apps, `n8n` agents, or API gateways:

| Layer | Examples | Typical cost | Strengths | Weaknesses / Role |
|---|---|---|---|---|
| **1. Physical GPU server** *(on-premise)* | Existing RTX 4090 (24 GB) + Tier 1/2/3 nodes (24 GB / A100 80 GB / PRO 6000 96 GB) | Capex + ~$800–1,300/yr OPEX | Always on; privacy-safe local Nemotron/open models; zero card limits; hands-on learning | High late-2026 prices; queues during peaks; upkeep falls to small team |
| **2. CPU VPS / app server** *(separate from GPU)* | Existing King's CPU server, or external VPS (4 vCPU, 8 GB RAM: Hetzner ~$7–11/mo; DigitalOcean/Linode $48/mo, checked 2026-12) | $0 on existing server, or ~$84–576/yr external | Isolates `n8n` agentic workflows, `LiteLLM` key proxy, student agent backends & portal SSO from GPU jobs | CPU/RAM only; no GPU inference (calls local GPU endpoint or APIs) |
| **3. Cloud GPU server** *(free + rental bursts)* | Kaggle (2×T4), Colab free, Modal ($30/mo), RunPod, Vast.ai, Jarvislabs, AWS credits, DataHub/YetiCloud.AI (NPR) | $0 free; L4 ~$0.33–0.44/h; A100 80 GB ~$0.84–1.49/h | Cheapest at current volume; bursts for 30 DL projects & 14B–70B fine-tuning | Needs international card (unless NPR cloud); quotas on free tiers |
| **4. Agentic & LLM API keys** *(separate pool)* | OpenRouter org + optional LiteLLM on VPS across **Gemini, Claude, GPT, Nemotron, Llama, Qwen, DeepSeek, Kimi K3** | ~$0.60–2.60 per 12M-token project on cheap tier | No GPU needed for ~100 chatbot/RAG/agent apps; hard per-key caps & model allow-lists | Needs international card; PRC-hosted endpoints unsuitable for sensitive data |

## 3. Costs at our volume

### Free compute resources (NPR 0, checked 2026-12)

Use free tiers before spending cloud GPU or local workstation hours (full limits and sources in [cloud-gpu-options.md](cloud-gpu-options.md) §1 and §3):

| Service | GPU / compute | Free quota | Best fit for King's | Caveat / Nepal note |
|---|---|---|---|---|
| **Kaggle Notebooks** | 2× T4 (32 GB) or P100 16 GB; TPU | ~30 GPU-h/wk, 12 h sessions (UNVERIFIED) | Default coursework ML, small DL, 7B QLoRA | Phone verification; works in Nepal |
| **Google Colab (free)** | T4 reported (dynamic) | ≤12 h sessions, dynamic limits | Quick class notebooks & experiments | Unreliable for long training runs |
| **Lightning AI (Free)** | T4, L4, L40S, A100, H100 + CPU Studio | 40 credits/mo (~50 L4-h, UNVERIFIED); 50 GB storage | Persistent Studios & short A100/H100 tests (4 h cap) | 2 concurrent single-GPU Studios |
| **Modal (Starter & Academic)** | T4 to H100 (serverless) | **$30/mo** free; up to **$10,000** academic credits | Python batch jobs, inference endpoints, MSAI research | Not interactive notebooks; academic application |
| **Hugging Face ZeroGPU** | 48 GB / 96 GB PRO 6000 | 5 min/day free (2 min unauth; 40 min PRO) | Student Gradio AI demo showcases | Inference demos only, not training |
| **AWS Research / Azure Students** | AWS GPUs / Azure $100 | Up to **$5,000** student / faculty grants (AWS); **$100/yr** (Azure) | Faculty/MSAI research bursts; CPU/API cloud labs | Nepal eligible on AWS; Azure GPU quota often 0 |

### Recurring, per year

| Item | Estimate | Basis |
|---|---|---|
| Cloud GPU for ~30 deep learning projects | ~$400 (range $200–530) | ~900 GPU-hours at RunPod L4 $0.44/h |
| Cloud GPU for MSAI fine-tuning | ~$600 | ~500 A100-hours at $1.19/h (assumed 10 projects × 50 h) |
| Shared API credit pool, ~100 projects | ~$1,050–1,200 | $5 default cap per project, $10 top-up, a few $25 demo caps, plus 5.5% gateway fee |
| **Total recurring** | **~$2,200–2,400 (≈ NPR 3.3–3.6 lakh)** | |

### One-time, if we buy hardware (landed in Nepal)

Landed cost is estimated at about 1.19 × the US price: 5% customs duty, 13% VAT, plus freight. The duty rate is UNVERIFIED against the official 2083/84 tariff.

Because King's **already has one RTX 4090 (24 GB)** server (shared with video editing, D-010), the phased hardware ladder below keeps Tier 1 at the **24 GB class** (instead of stepping down to 16 GB) and frames **3 phased options** by resource and budget around an **A100 80 GB** middle target:

| Phase / Tier | Hardware option | US price | Landed in Nepal | Concurrent users & local models (incl. Nemotron) |
|---|---|---|---|---|
| **Existing baseline** | **1 × RTX 4090 (24 GB)** (shared with video editing) | Already owned | — | Off-hours portal node; ~15–25 users on 8B, ~2–5 on Nemotron 3 Nano Q4; no MIG |
| **Phase 1 / Tier 1 (Entry 24 GB)** | **Similar 24 GB workstation**: **RTX PRO 4000 Blackwell 24 GB** ECC *(or used RTX 4090 24 GB; D-009 baseline was RTX 5070 Ti 16 GB)* | ~$5,000–6,600 | **~$6,000–7,850 (≈ NPR 8.9–11.6 lakh)** | Doubles 24 GB campus capacity alongside off-hours 4090; ~15–25 users on 8B, fits **Nemotron 3 Nano (30B-A3B)** Q4 tightly |
| **Phase 2 — Step-down** | **RTX 5090 (32 GB)** *(or **RTX PRO 5000 48 GB** ECC)* | ~$12,000–16,500 | **~$14,300–19,650 (≈ NPR 21–29 lakh)** | **~35–60 users** on 8B / Nemotron 3 Nano Q4; **~10–15** on 32B Q4; workstation-friendly; no MIG on 5090 |
| **Phase 2 — Middle (A100)** | **NVIDIA A100 80 GB PCIe** server *(used/refurb vs. new enterprise)* | ~$11,500–14,000 (used) · ~$21,500–31,500 (new) | **≈ NPR 20–25 lakh** (used) · **≈ NPR 38–56 lakh** (new) | **~60–100+ users** on 8B–14B / Nemotron 3 Nano; **~5–15** on **Nemotron 3 Super (120B-A12B)** Q4 & 70B Q4; **MIG ×7**; passive server chassis required |
| **Phase 3 — Step-up** | **RTX PRO 6000 Max-Q (96 GB)** *(Build B; or **H200 NVL 141 GB** ceiling)* | ~$20,000–25,000 *(H200 ~$40–45k+)* | **≈ NPR 35–44 lakh** *(H200 ≈ NPR 70–80+ lakh)* | **~60–100+ users** (H200: 100–200+) on 8B–32B; **~15–30** (H200: 30–50+) on Nemotron 3 Super Q4 / 70B; **MIG ×4** (PRO 6000 fits standard workstation + 3 kVA UPS) |
| **Future — Multi-GPU** | **4 × RTX PRO 6000** server | ~$100,000–130,000 | — | Research-scale (incl. Nemotron 3 Ultra / full multi-node); defer to 2027/28 |

Running cost for a single 300–500 W workstation (PRO 6000 Max-Q / A100 class) is about $800–1,300 per year, of which electricity is about $310. Tier 1 (24 GB) costs less to run.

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

## 5a. Existing RTX 4090, 3-tier phased upgrade proposal, and the GPU access portal

- **King's already has one RTX 4090 (24 GB),** but it is shared with video editing and other non-academic work [ESTIMATE: user]. It cannot guarantee GPU time for coursework, projects or a campus AI model, so a dedicated academic machine is still needed (D-010).
- **Proposed Tier 1 update (for user decision vs. D-009):** Because King's already owns a 24 GB RTX 4090, adding **one similar 24 GB-class dedicated GPU workstation** (**RTX PRO 4000 Blackwell 24 GB** ECC at ≈ NPR 8.9–10.3 lakh landed, or used 4090 at ≈ NPR 10.3–11.6 lakh) avoids dropping to 16 GB in Phase 1 while keeping the Phase 1 budget envelope near NPR 9–11 lakh. Combined with off-hours access to the existing 4090, the college gets two 24 GB nodes on the portal.
- **Proposed Phase 2 / Phase 3 options (for user decision):**
  1. **Step-down (≈ NPR 21–29 lakh landed):** **RTX 5090 32 GB** or **RTX PRO 5000 48 GB** workstation (~35–60 concurrent interactive users on 8B or Nemotron 3 Nano Q4).
  2. **Middle — A100 80 GB PCIe (≈ NPR 20–25 lakh used / ≈ NPR 38–56 lakh new):** Data-center server with **MIG ×7** (~60–100+ users on 8B–30B MoE; runs Nemotron 3 Super 120B-A12B Q4 & 70B Q4; needs passive server cooling).
  3. **Step-up (≈ NPR 35–44 lakh / ≈ NPR 70–80+ lakh ceiling):** **RTX PRO 6000 Max-Q 96 GB** (MIG ×4, fits standard workstation + 3 kVA UPS) or **H200 NVL 141 GB** (MIG ×7, 100–200+ users, server rack).
- **GPU access portal & separate CPU VPS.** Keep orchestration (`n8n` agent workflows, `LiteLLM` key proxy, student agent backends, and portal SSO/web UI) on a **separate CPU server / VPS** (existing King's server or a 4 vCPU / 8 GB RAM VPS, ~$7–48/mo) rather than inside the GPU box, so training runs or OOM errors never disrupt agent apps or workflow automation. The physical GPU node runs only compute services through one open-source portal (full design: [gpu-access-portal.md](gpu-access-portal.md)):
  - **JupyterHub** for browser notebooks, each student in their own container with CPU and RAM limits, signing in with the college Google account.
  - **A job queue (Slurm)** for training and fine-tuning runs, with per-student GPU-hour quotas and time limits so deadline peaks stay fair.
  - **A shared model endpoint (vLLM or Ollama)** that serves the campus AI model (e.g., **Nemotron 3 Nano** or 8B/14B models) to student apps through an OpenAI-compatible API.
  - **Booking and usage logs,** which also produce the evidence for Phase 2/3 upgrade triggers.
- **Option, not decided:** the existing 4090 joins the portal as a second GPU outside video-editing hours (for example, nights and weekends), if its owners agree.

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
| T1: 24 GB (PRO 4000 / 4090) | 5000 | 6600 | 6000 | 7850 |
| T2-Down: 32–48 GB (5090 / PRO 5000) | 12000 | 16500 | 14300 | 19650 |
| T2-Mid: A100 80 GB (used) | 11500 | 14000 | 13700 | 16650 |
| T2-Mid: A100 80 GB (new) | 21500 | 31500 | 25600 | 37500 |
| T3-Up: RTX PRO 6000 96 GB | 20000 | 25000 | 23800 | 29750 |
| T3-Max: H200 NVL 141 GB | 40000 | 45000 | 47600 | 53550 |
| Future: 4× PRO 6000 Server | 100000 | 130000 | 119000 | 154700 |

Landed ranges apply the 1.19 planning multiplier to the US range (UNVERIFIED duty rate). Note: D-009's 16 GB RTX 5070 Ti baseline sits at $5,000–5,500 US ($6,000–6,500 landed).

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
| RTX PRO 4000 / 4090 (Tier 1) | 24 |
| RTX 5090 (Tier 2 step-down) | 32 |
| RTX PRO 5000 (Tier 2 step-down) | 48 |
| A100 80 GB PCIe (Tier 2 middle) | 80 |
| RTX PRO 6000 Max-Q (Tier 3 step-up) | 96 |
| H200 NVL (Tier 3 ceiling) | 141 |

