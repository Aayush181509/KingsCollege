> **Research note, checked 2026-12.** Compiled by AI-assisted web research on 2026-12-10. Every price carries its source and date inline; items marked UNVERIFIED need confirmation before any purchase or budget commitment. Prices are moving quickly in late 2026, so re-check before use. Summary and recommendation: `06-infrastructure/compute-recommendation.md`.

> **Naming note:** this note calls its builds "entry", "Tier 2" and "Tier 3". In this project they are **Build A** (entry), **Build B** (full 96 GB workstation) and **Build C** (multi-GPU server). The project's budget tiers (D-007) are a separate concept.

# On-Premise GPU Hardware for the College AI Center (Kathmandu): Research Findings

Prepared: 2026-12-10. All prices were looked up on the web in December 2026. Each claim carries its source URL and "checked 2026-12". A claim marked **UNVERIFIED** is an estimate, a reasoned assumption, or a figure I could not confirm from a primary or dated source. A claim marked **(search excerpt)** comes from a search-engine summary of the page; I could not open the page itself.

---

## 0. Read this first: the market in December 2026

Hardware buying in late 2026 is unusual. An AI-driven memory shortage has pushed GPU, DRAM and SSD prices far above launch MSRPs. **Do not budget from 2025 price lists.**

- **RTX 5090:** MSRP $1,999. US street price is about $6,800 (notebookcheck, 29–30 Nov 2026, https://www.notebookcheck.net/RTX-5090-prices-finally-drop-but-prices-of-other-GPUs-rise-another-7-worldwide.1462929.0.html, checked 2026-12). GPU Poet's December 2026 lowest average is $6,443, with a daily range of $6,235–$6,812 (https://gpupoet.com/gpu/learn/price/december-2026/nvidia-geforce-rtx-5090, checked 2026-12).
- **RTX 5090 supply:** There are reports, unconfirmed by NVIDIA, that GB202 supply for the RTX 5090 has ended (Tom's Hardware, Oct 2026, https://www.tomshardware.com/pc-components/gpus/nvidia-reportedly-halts-geforce-rtx-5090-production-in-favor-of-ai-data-center-and-professional-gpus-impending-supply-drought-expected-to-drive-up-prices-rtx-5080-24gb-rumored-as-new-gaming-flagship, checked 2026-12). **UNVERIFIED** (rumour).
- **RTX PRO 6000 Blackwell 96 GB:**
  - Launch street price was about $8,565.
  - NVIDIA Marketplace: $13,250 in June 2026, then $16,000 in August 2026, marked unavailable (Igor's Lab, 14 Aug 2026, https://www.igorslab.de/en/nvidia-rtx-pro-6000-blackwell-16000-dollar-96-gb-workstation-gpu-price-increase/, checked 2026-12).
- **DGX Spark 128 GB:** Rose from $3,999 to $4,699 to $6,950. A 64 GB version launched at $4,999 from 23 Oct 2026 (Hardware Busters, 2 Oct 2026, https://hwbusters.com/news/nvidia-dgx-spark-64gb-arrives-at-4999-as-the-128gb-model-jumps-to-6950/, checked 2026-12).
- **DDR5 memory:**
  - The cheapest 32 GB DDR5-6000 kit costs about $430–440. TrendForce expects contract prices up another 13–18% in Q4 2026, stabilising only in late 2027 (notebookcheck, 6 Dec 2026, https://www.notebookcheck.net/1470130.html, checked 2026-12).
  - A 64 GB DDR5 ECC RDIMM costs about $2,064 per module, or $32.25/GB (search excerpt, Capital & Compute, Aug 2026, https://capitalandcompute.net/memory-prices/server/, checked 2026-12).
- **Practical consequence:**
  - System RAM and server RDIMMs are now a large share of build cost.
  - Prices move weekly. Get fresh quotes immediately before issuing a purchase order and keep a contingency of 15–20% (**UNVERIFIED**, my recommendation).
  - Buy the one workstation now if needed. Postpone the Tier 3 server until prices ease, which TrendForce expects in late 2027 to 2028 (notebookcheck link above).

**Exchange rate used throughout:** Nepal Rastra Bank official rate for 2026-12-10 is USD 1 = NPR 147.76 (buy) / **NPR 148.36 (sell)**. Source: NRB forex API, https://www.nrb.org.np/api/forex/v1/rates?from=2026-12-01&to=2026-12-10&per_page=20&page=1 (checked 2026-12-10). The rate was NPR 147.99 on 1 Dec and NPR 149.06 on 5–7 Dec. I use **NPR 148.4/USD**.

---

## 1. VRAM and compute requirements per workload

### 1.1 LLM inference (weights only, GGUF quantisation via llama.cpp/Ollama)

**Data sources for the file sizes:**
- 7B, 14B, 32B: Qwen2.5 Instruct GGUF by bartowski on Hugging Face:
  - 7B: https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF
  - 14B: https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF
  - 32B: https://huggingface.co/bartowski/Qwen2.5-32B-Instruct-GGUF
- 70B: Llama 3.1 70B Instruct GGUF, https://huggingface.co/bartowski/Meta-Llama-3.1-70B-Instruct-GGUF

All checked 2026-12.

| Model size | 4-bit (Q4_K_M) file | 8-bit (Q8_0) file | Practical VRAM for 4-bit, 1 user, ~8K context | Practical VRAM for 8-bit | Fits on |
|---|---|---|---|---|---|
| 7B | 4.68 GB | 8.10 GB | ~6–8 GB | ~10–12 GB | any 12–16 GB card |
| 14B | 8.99 GB | 15.70 GB | ~11–12 GB | ~18–20 GB | 4-bit: 16 GB card. 8-bit: 24 GB+ |
| 32B | 19.85 GB | 34.82 GB | ~22–24 GB | ~38–40 GB | 4-bit: 24–32 GB card. 8-bit: 48 GB+ |
| 70B | 42.52 GB (Q6_K 57.89, Q3_K_M 34.27) | 74.98 GB | ~46–48 GB | ~80 GB | 4-bit: 48 GB+ (RTX PRO 5000/6000, DGX Spark, Mac Studio, 2×RTX 5090). 8-bit: 96 GB card |

**How the "practical VRAM" columns were built (UNVERIFIED):**
- They equal file size plus KV cache plus about 1–3 GB runtime overhead.
- The KV cache grows with context length and with the number of concurrent users.
- A shared multi-user server such as vLLM needs considerably more headroom than one person in Ollama.

**Inference speed is limited mostly by memory bandwidth.**
- The RTX 5090 and RTX PRO 6000 both have 1,792 GB/s.
- DGX Spark has 273 GB/s (https://www.nvidia.com/en-us/products/workstations/dgx-spark/, checked 2026-12).
- Measured by LMSYS (https://lmsys.org/blog/2025-10-13-nvidia-dgx-spark/, checked 2026-12):
  - GPT-OSS 20B decode: 215 tok/s on RTX PRO 6000, 205 tok/s on RTX 5090, 49.7 tok/s on DGX Spark.
  - Llama 3.1 70B FP8 on DGX Spark: 2.7 tok/s decode (803 tok/s prefill).
  - Llama 3.1 8B FP8 on DGX Spark at batch 32: 368 tok/s aggregate.
- Llama 3.3 70B at Q4 on an RTX PRO 6000 runs at about 30–45 tok/s single-stream under vLLM (search excerpt, Spheron, https://www.spheron.network/blog/dgx-spark-vs-rtx-pro-6000-blackwell-which-local-ai-box-wins/, checked 2026-12). **UNVERIFIED** (vendor blog).

### 1.2 Fine-tuning

The Unsloth minimum VRAM table (https://unsloth.ai/docs/get-started/beginner-start-here/unsloth-requirements, checked 2026-12) gives these minimums. They assume batch size 1–3, and Unsloth notes that some models need more.

| Model | QLoRA (4-bit base) | LoRA (16-bit base) |
|---|---|---|
| 7B | 5 GB | 19 GB |
| 8B | 6 GB | 22 GB |
| 14B | 8.5 GB | 33 GB |
| 32B | 26 GB | 76 GB |
| 70B | 41 GB | 164 GB |

These are Unsloth's optimised minimums. Plain Hugging Face PEFT/TRL with realistic batch and sequence lengths (2K–4K) typically needs **1.5–2× more** (**UNVERIFIED** rule of thumb).

- **Planning target for 7B–14B QLoRA with comfortable batch sizes:** 24 GB.
- **Planning target for 14B LoRA in 16-bit:** 48 GB+.
- **Reference point:** The QLoRA paper fine-tuned a 65B model "on a single 48GB GPU" (Dettmers et al., https://arxiv.org/abs/2305.14314, checked 2026-12).
- **Full fine-tuning is out of scope for one workstation.** Mixed-precision training needs about 6 bytes/param for weights, 8 for Adam states and 4 for gradients, so about 18 bytes per parameter before activations. That is roughly 126 GB for a 7B model. Hugging Face, https://huggingface.co/docs/transformers/model_memory_anatomy (checked 2026-12).

### 1.3 Typical course deep learning (CNNs, small transformers)

- ResNet/U-Net/ViT-small on CIFAR/ImageNet subsets, or BERT-base fine-tuning, usually fits in **8–16 GB** at moderate batch sizes.
- Most of the 30 yearly DL projects will be satisfied by a 16–24 GB slice of a GPU.
- **UNVERIFIED:** general practitioner experience, not a cited benchmark. The "activations scale with batch × seq_len" caveat from the Hugging Face page above applies.

### 1.4 Summary: what VRAM covers which workload

| Workload | Minimum | Comfortable |
|---|---|---|
| Course CNNs, transformers, BERT fine-tuning | 8–12 GB | 16–24 GB |
| QLoRA 7B / 14B | 6 / 9 GB | 24 GB |
| LoRA 16-bit 7B / 14B | 19 / 33 GB | 48 GB |
| Inference 7B–14B (4–8 bit) | 8–16 GB | 24 GB |
| Inference 32B 4-bit / 8-bit | 24 GB / 40 GB | 32 GB / 48 GB |
| Inference 70B 4-bit / 8-bit | 48 GB / 80 GB | 64 GB / 96 GB |
| RAG (embedding model + 8–32B generator + vector DB) | 16 GB | 32–48 GB |

**Conclusion:** A single **96 GB** card covers every target workload on one GPU, including 70B at 8-bit and 14B 16-bit LoRA. A **32 GB** card covers everything except 70B inference and 14B 16-bit LoRA.

### 1.5 Local Nemotron 3 & Open-Weight MoE Models (checked 2026-12)

NVIDIA's Nemotron 3 family uses a hybrid Mixture-of-Experts (MoE) + Mamba-Transformer architecture, so *active* parameters per token are much smaller than total weights (making local inference fast once weights fit in VRAM):

| Model | Total / Active params | 4-bit / NVFP4 VRAM | FP8 / BF16 VRAM | Practical single-GPU host | Sources (checked 2026-12) |
|---|---|---|---|---|---|
| **Nemotron 3.5 Decision 8B** | 8B | ~7.09 GB (NVFP4) | ~17 GB (BF16) | Any 16–24 GB card (agent routing, tool gating) | https://huggingface.co/ , https://cellcog.ai/ |
| **Nemotron 3 Nano** (incl. Omni) | ~30B–31.6B / ~3B–3.6B active | ~18–24 GB | ~35–60+ GB | Fits 24 GB tightly; **32 GB+ recommended** for multi-user KV cache | https://nvidia.com/ , https://localaimaster.com/ , https://willitrunai.com/ |
| **Nemotron 3 Super** | ~120B / ~12B active | ~60–87 GB (Q4_K_M) | 240+ GB | **A100 80 GB** (tight KV) or **RTX PRO 6000 96 GB** / **H200 NVL 141 GB** | https://localaimaster.com/ , https://mindstudio.ai/ |
| **Nemotron 3 Ultra** | ~550B / ~55B active | Multi-node NVFP4 | Multi-node | Out of single-workstation scope (4× B200 / 8× H100); call via OpenRouter | https://nvidia.com/ , https://oflight.co.jp/ |

---

## 2. Candidate GPUs and systems, December 2026

| Option | Memory | Bandwidth | Power | Current USD price (checked 2026-12) | Notes |
|---|---|---|---|---|---|
| **GeForce RTX 5060 Ti 16 GB** | 16 GB GDDR7 | **UNVERIFIED** (~448 GB/s) | ~180 W **UNVERIFIED** | ~$735 global average, MSRP $429 (notebookcheck 29 Nov 2026, link §0). $773–830 US (search excerpt, https://www.pcgamer.com/best-graphics-card-deals-today) | Cheapest CUDA 16 GB. Lab/teaching card |
| **GeForce RTX 5070 Ti 16 GB** | 16 GB GDDR7 | **UNVERIFIED** (~896 GB/s) | ~300 W **UNVERIFIED** | $1,339.99 cheapest US, 6 Nov 2026, MSRP $749 (search excerpt, TechPowerUp/VideoCardz, https://www.techpowerup.com/354549/nvidia-rtx-5070-ti-climbs-usd-160-in-eight-days-now-79-over-msrp). ~$1,260 global average (notebookcheck, link §0) | Still in production |
| **GeForce RTX 5080 16 GB** | 16 GB | ~960 GB/s **UNVERIFIED** | 360 W (https://wccftech.com/nvidia-geforce-rtx-5090-rtx-5080-gpu-tbp-gb202-575w-gb203-360w/) | $1,579–2,250 US (search excerpts: https://www.digitalcitizen.life/nvidia-rtx-5080-reaches-2250-as-graphics-card-prices-surge-across-amd-intel-and-geforce-lineups/) | Same VRAM as the 5070 Ti at a higher price. Poor value for AI. A 24 GB "5080 Super" is rumoured for Q1 2027 (https://www.eteknix.com/hub/rtx-50-super/), **UNVERIFIED** |
| **RTX PRO 4000 Blackwell 24 GB** | 24 GB GDDR7 ECC (192-bit) | **UNVERIFIED** | Single-slot workstation | $1,200–1,800 US retail (search excerpts: https://www.newegg.com/ , https://www.bhphotovideo.com/ , https://microless.com/ , checked 2026-12) | Cheapest new **24 GB ECC** workstation card; matches the existing campus RTX 4090's 24 GB capacity for Tier 1 |
| **GeForce RTX 4090 24 GB (used)** | 24 GB GDDR6X | ~1,008 GB/s **UNVERIFIED** | 450 W **UNVERIFIED** | ~$2,100–2,600 used, Aug–Sep 2026 data (search excerpts: https://resaleprices.com/gpu/nvidia-rtx-4090, https://bestvaluegpu.com/history/new-and-used-rtx-4090-price-history-and-specs) | Out of production. No warranty when used. Existing campus video-editing server already has one (D-010) |
| **GeForce RTX 5090 32 GB** | 32 GB GDDR7, 512-bit | 1,792 GB/s | 575 W TGP (https://www.tomshardware.com/pc-components/gpus/nvidia-geforce-rtx-5090-review) | ~$6,400–6,800 street, MSRP $1,999 (GPU Poet, notebookcheck, §0) | Fastest consumer card. No MIG. Supply uncertain. Blower/2-slot pro cooling not standard |
| **AMD Radeon AI PRO R9700 32 GB** | 32 GB GDDR6 | ~640 GB/s **UNVERIFIED** | ~300 W **UNVERIFIED** | MSRP $1,299 at Oct 2025 launch, $1,244–1,267 at launch retailers (https://overclock3d.net/news/gpu-displays/amd-unveils-its-1299-radeon-ai-pro-r9700-32gb-workstation-gpu/, https://wccftech.com/amd-radeon-ai-pro-r9700-32-gb-gpu-listed-pricing-around-1250-half-price-nvidia-rtx-pro-blackwell-24-gb/). **Dec 2026 price UNVERIFIED** | Cheapest 32 GB card. ROCm rather than CUDA means more friction for students following CUDA-based tutorials (bitsandbytes, Unsloth, etc.) **UNVERIFIED** |
| **RTX PRO 5000 Blackwell 48 GB** | 48 GB GDDR7 ECC | **UNVERIFIED** | 300 W **UNVERIFIED** | $4,199–4,569 launch; **$8,499–10,000+** Dec 2026 retail, ~$6,630 secondary (search excerpts: https://gpupoet.com/ , https://www.newegg.com/ , checked 2026-12) | Active workstation card with ECC; fits 32B Q8 and Nemotron 3 Nano BF16 |
| **NVIDIA L40S 48 GB** | 48 GB GDDR6 ECC | **UNVERIFIED** | Passive server | $8,400–11,500 US retail/secondary (search excerpts: https://gpupoet.com/ , https://www.newegg.com/ , checked 2026-12) | Passive data-center card; requires server chassis airflow |
| **RTX PRO 5000 Blackwell 72 GB** | 72 GB GDDR7 ECC, 384-bit | 1,344 GB/s | 300 W TGP (Puget, https://www.pugetsystems.com/parts/Video-Card/NVIDIA-RTX-PRO-5000-Blackwell-72GB-PCI-E-16522/) | **$12,900–14,000** retail card; pre-built workstations from $22,999 (https://www.newegg.com/ , checked 2026-12); NZ$14,999 + GST at PB Tech | Good 70B-at-4-bit card if priced well below the PRO 6000 |
| **NVIDIA A100 80 GB PCIe** | 80 GB HBM2e ECC | ~2.0 TB/s | Passive server (~250–300 W) | **$6,000–8,000** used/refurb (range $4k–8.8k); **$16,000–26,000** new retail (tier-1 OEM $9.5k–14k) (search excerpts: https://jarvislabs.ai/ , https://gpupoet.com/ , https://www.newegg.com/ , checked 2026-12) | **MIG ×7**, ~3.5–5× 4090 throughput on 8B under vLLM. Passive cooling: requires server chassis & high-airflow rack, not a desktop tower; used units lack OEM warranty |
| **RTX PRO 6000 Blackwell Workstation Ed. 96 GB** | 96 GB GDDR7 ECC | 1,792 GB/s | 600 W | NVIDIA Marketplace $16,000, Aug 2026, unavailable (Igor's Lab, §0). Newegg listings $9,943 and $11,989 (Server Ed.), undated (search excerpts, https://www.newegg.com/p/9SIA7ABKJB2537, https://newegg.com/p/N82E16814132104) | 4,000 FP4 AI TOPS (sparse) (https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000.md). **MIG up to 4 instances** on R580 ≥ 580.82.07 drivers (NVIDIA MIG guide, https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html). Users report a VBIOS ≥ 98.02.55 is needed (https://forums.developer.nvidia.com/t/mig-not-available-on-rtx-pro-6000-blackwell-vbios-requirement/366155) |
| **RTX PRO 6000 Blackwell Max-Q 96 GB** | 96 GB GDDR7 ECC | 1,792 GB/s | **300 W** (Igor's Lab, §0) | Similar to the Workstation Ed. Launch listing $8,561 (Tom's Hardware, https://www.tomshardware.com/pc-components/gpus/nvidia-rtx-pro-6000-blackwell-gpu-is-listed-for-usd8-565-at-us-retailer-26-percent-more-expensive-than-the-last-gen-rtx-6000-ada). Current price ~$10k–16k **UNVERIFIED** | Blower cooler. Half the power for roughly 10–15% less performance **UNVERIFIED**. Two fit in one workstation. MIG ×4 per the NVIDIA product page |
| **NVIDIA H100 NVL 94 GB / H200 NVL 141 GB** | 94 GB HBM3 / 141 GB HBM3e ECC | Up to 4.8 TB/s (H200 NVL) | Passive server | H100 NVL **$35,000–40,000**; H200 NVL **$31,000–34,000+** (up to $39,900 retail) card-only (search excerpts: https://newegg.com/ , https://gpupoet.com/ , https://computeprices.com/ , checked 2026-12) | **MIG ×7**, enterprise data-center card; requires server chassis, high-power rack & precision cooling |
| **NVIDIA DGX Spark 128 GB** (GB10) | 128 GB LPDDR5X unified | 273 GB/s | 240 W PSU, 140 W chip TDP | $6,950 (Founders Ed.). 64 GB OEM version from $4,999 (Hardware Busters, §0) | Holds 70B/120B models but decodes slowly (2.7 tok/s 70B FP8, per LMSYS). Arm CPU and DGX OS. Good prototyping box, poor multi-user server |
| **Apple Mac Studio M5 Ultra** | 96–512 GB unified | 1.2 TB/s | **UNVERIFIED** | $5,499 (96 GB), $6,799 (80-core GPU, 96 GB) (search excerpts, https://www.techrepublic.com/article/news-apple-mac-studio-m5-ultra-5499-worth-it/). 512 GB from $22,299 (https://www.techrepublic.com/article/news-apple-mac-studio-512gb-ram-price-specs/). Macworld, 25 Aug 2026: 256 GB/16 TB = $18,299 (https://www.macworld.com/article/3220024/apple-announces-the-m5-ultra-mac-studio-with-up-to-512gb-of-ram.html) | Excellent large-model inference (MLX/llama.cpp). No CUDA, so weak for teaching standard PyTorch/CUDA training, QLoRA (bitsandbytes), vLLM or MIG. Not recommended as the primary teaching box |

**Assessment for this college:** stay on NVIDIA/CUDA. Course material, Unsloth/bitsandbytes/vLLM, and student tutorials assume it.

- **96 GB RTX PRO 6000 (Max-Q preferred):** the only single card that covers every listed workload. It also supports MIG, so it can be partitioned for several students.
- **RTX 5090:** the "good enough" alternative at roughly half the GPU cost. It loses 70B inference, 14B 16-bit LoRA and MIG isolation.

---

## 3. Three build specifications

**Notes for all three builds:**
- Prices are US street prices before Nepal import taxes, freight and dealer margin. See §4 for the Nepal landed multiplier.
- Component prices marked UNVERIFIED are my estimates. I did not find a dated December 2026 listing for them.

### (a) Minimum entry workstation: about $5,000–5,500

Best for course DL, QLoRA up to 14B, inference up to 14B at 8-bit or 32B at 3–4-bit with CPU offload.

| Part | Choice | USD (checked 2026-12) |
|---|---|---|
| GPU | RTX 5070 Ti 16 GB (alternatively RTX 5060 Ti 16 GB to save ~$550) | ~$1,260–1,340 (§2) |
| CPU | AMD Ryzen 9 9950X (16C/32T) | ~$499, TechSpot price history 11 Jul 2026 (search excerpt, https://www.techspot.com/products/processors/amd-ryzen-9-9950x.297429/). Dec price **UNVERIFIED** |
| Motherboard | X870 ATX | ~$300 **UNVERIFIED** |
| RAM | 64 GB DDR5 (2×32 GB) | ~$860–900. The cheapest 32 GB kit is $430–440 (https://www.notebookcheck.net/1470130.html). A 64 GB kit is estimated at about 2× **UNVERIFIED** |
| Storage | 2 TB NVMe (OS/home) + 4 TB NVMe (datasets/models) | $306 + $674 (Lowpi Amazon medians, 2 Dec 2026, https://lowpi.com/us/blog/ssd-prices-december-2026) |
| PSU | 1000 W 80+ Gold/Platinum ATX 3.1 | ~$180–220 **UNVERIFIED** |
| Case + cooling | Airflow tower, 360 mm AIO or large air cooler | ~$250 **UNVERIFIED** |
| Network | Onboard 2.5 GbE (add a 10 GbE NIC later) | $0–120 **UNVERIFIED** |
| UPS | 3 kVA online double-conversion (Nepal: Prolink PRO903-ERL long-run, NPR 99,000 ≈ $667) | Maxnepal listing (search excerpt, https://maxnepal.com.np/prolink-3kva-long-run-rack-tower-online-ups-with-lcd-pro903-erl). Battery runtime depends on the external bank, **UNVERIFIED** |
| **Total** | | **≈ $5,000–5,500** |

### (b) Recommended Tier 2 workstation: about $20,000–25,000

| Part | Choice | USD (checked 2026-12) |
|---|---|---|
| GPU | **NVIDIA RTX PRO 6000 Blackwell Max-Q 96 GB** (300 W, blower, MIG ×4, ECC) | **Plan $13,000.** Range $9,943 (Newegg, undated) to $16,000 (NVIDIA Marketplace, Aug 2026). See §0 and §2 |
| CPU | AMD Ryzen 9 9950X 16C. Upgrade to Threadripper 9960X 24C ($1,499 MSRP, https://www.tomshardware.com/pc-components/cpus/threadripper-9000-cpus-will-revive-the-hedt-market-on-july-31-starting-at-usd1-499-for-24-cores-the-flagship-64-core-chip-will-set-you-back-usd4-999) only if a second or third GPU and RDIMM ECC are wanted | ~$500 |
| Motherboard | X870E workstation board (e.g., ASUS ProArt) with two x8/x8 PCIe 5.0 slots for a future second Max-Q | ~$450 **UNVERIFIED** |
| RAM | 128 GB DDR5 (2×64 GB). Rule: system RAM ≥ GPU VRAM for model loading | ~$1,850–3,400. Crucial Pro 128 GB kit at $1,852 on 22 Sep 2026; another 128 GB kit at $3,399 (search excerpts: https://datacenterdisk.com/ram/ddr5/128gb, https://www.tomshardware.com/pc-components/ram/memory-prices-climb-500-percent-in-12-months-up-to-10x-the-lowest-ever-tracked-prices-128gb-of-ddr5-now-usd3-399). Plan **$2,500** |
| Storage | 2 TB NVMe boot/home + 2×4 TB NVMe (models/datasets, RAID-1 or separate) + 2×16 TB HDD for backups | $306 + 2×$674 (Lowpi, above) + ~$600 HDD **UNVERIFIED** |
| PSU | 1600 W 80+ Platinum (headroom for a second 300 W GPU) | ~$400 **UNVERIFIED** |
| Case + cooling | Full tower, front-to-back airflow, 360 mm AIO for the CPU. The Max-Q blower exhausts out the rear | ~$350 **UNVERIFIED** |
| Network | 10 GbE NIC (SFP+ or RJ-45) to the campus switch | ~$150 **UNVERIFIED** |
| UPS | 3 kVA online double-conversion with an extended battery module for ≥15–20 minutes at ~600 W, plus auto-shutdown (NUT). US reference: APC SRT3000 $3,720–4,874 (search excerpts, https://www.shi.com/product/31334123/APC-Smart-UPS-SRT-3000VA-RM). Nepal Prolink 3 kVA online Rs 99,000–330,000 (https://maxnepal.com.np/pro903-ers-prolink-3kva-rack-tower-online-ups-lcd-6xiec1xc19) | ~$700–4,000 |
| Software | Ubuntu 24.04 LTS, NVIDIA R580+ driver, CUDA, Docker, JupyterHub, Slurm, vLLM/Ollama | $0 |
| **Total** | | **≈ $20,000–25,000. Planning figure ≈ $22,000** |

**Why the Max-Q rather than the 600 W Workstation Edition:**
- Same 96 GB and the same MIG ×4 capability.
- Half the heat and power, which matters on a 3 kVA UPS and in a room that may lack precision cooling.
- A blower cooler lets a second card be added later, turning this machine into a 2-GPU, 192 GB node.

**Fallback Tier 2 if the PRO 6000 is unobtainable or the budget is about $12k:** the same platform with an **RTX 5090 32 GB** (~$6,800), for about $14,000 total.
- **Loses:** 70B inference on one GPU, 14B 16-bit LoRA, MIG isolation, ECC, and the vendor's professional warranty channel.

**Optional companion:** a DGX Spark 128 GB ($6,950) as a "big-model sandbox" for MSAI theses (70B–120B experiments) while the main box serves classes.

### (c) Tier 3 multi-GPU server (later, once demand is proven): about $100,000–130,000

| Part | Choice | USD |
|---|---|---|
| GPUs | 4× RTX PRO 6000 Blackwell **Server Edition** 96 GB (passive, 600 W each). 384 GB total, up to 16 MIG instances | 4 × ~$12,000–16,000 = $48,000–64,000. Newegg Server Ed. listing $11,989 (search excerpt, undated, https://newegg.com/p/N82E16814132104) |
| Chassis | 4U GPU server barebone (Supermicro/ASUS/Gigabyte), 4–8 double-width slots, redundant 2,700–3,000 W Titanium PSUs | ~$8,000–12,000 **UNVERIFIED** |
| CPU | 1× AMD EPYC 9005 series, 32–64 cores | ~$3,000–6,000 **UNVERIFIED** |
| RAM | 512 GB DDR5 ECC RDIMM (8×64 GB). About 1.3× total VRAM | 8 × ~$2,064 = ~$16,500 (search excerpt, Capital & Compute Aug 2026, §0) |
| Storage | 2× 1.92 TB NVMe boot (RAID-1) + 4× 7.68 TB U.2 NVMe for data. Separate NAS for backups | ~$6,000–9,000 **UNVERIFIED** |
| Network | 25 GbE dual-port (100 GbE if a second node is planned) | ~$500–1,500 **UNVERIFIED** |
| Power | Dedicated 3-phase circuit. Expect ~3.2 kW sustained, peak ~3.6 kW | Electrical work **UNVERIFIED** |
| UPS/backup | 10 kVA online UPS with a 15–30 min battery bank, plus a diesel generator or campus generator tie-in with ATS | ~$6,000–12,000 **UNVERIFIED** |
| Cooling | Rack in a dedicated room with ≥ 3.5 kW (≈ 1 TR) of precision or inverter split AC, N+1 | ~$3,000–8,000 **UNVERIFIED** |
| Rack, PDU, KVM | 42U rack, metered PDU | ~$1,500–3,000 **UNVERIFIED** |
| **Total** | | **≈ $100,000–130,000** (memory and GPU pricing dominate) |

**Lower-cost Tier 3 variant:** 4× RTX PRO 6000 Max-Q (300 W each, 1.2 kW GPU total) in a workstation-class tower or 4U.
- Fits a 6 kVA UPS and a single-phase circuit.
- Gives up about 10–15% performance (**UNVERIFIED**).

---

## 4. Nepal-specific factors

### 4.1 Import duty and VAT

- **General rule:**
  - Customs duty is levied on the CIF value.
  - VAT of **13%** is charged on CIF + customs duty.
  - Duty rates range from 0% to 80% by HS line.
  - US Commercial Service Nepal guide, published 15 Jun 2026: https://www.trade.gov/country-commercial-guides/nepal-import-tariffs (checked 2026-12).
- **HS 8473.30 (computer parts, the usual line for loose GPUs, RAM and SSDs):** 5% customs + 13% VAT. iWishBag Nepal customs table: https://www.iwishbag.com/import-duty-nepal/computer-parts (checked 2026-12). That page uses 8473.30 as its representative line for GPUs.
- **HS 8471 (computers):** lines range 0–13% duty. Laptops (8471.30) are 0% duty + 13% VAT. Some complete-system lines (8471.41/49) are listed at 13% (https://www.iwishbag.com/import-duty-nepal/laptops, checked 2026-12).
- **Status of the iWishBag figures:** **UNVERIFIED against the official Department of Customs tariff schedule 2083/84.**
  - I could not retrieve the schedule. customs.gov.np publishes it under "Customs Tariff Rates".
  - The Finance Act 2083 reduced customs duty tiers from 11 to 7 and abolished excise on 360 items. Budget presented 29 May 2026, effective 16 Jul 2026 (https://lawalpine.com/blog/budget-2083-84-tax-changes-in-nepal, https://english.ratopati.com/story/64640/11-tier-customs-duty-rate-limited-to-7-tiers, checked 2026-12).
  - Individual rates for 8471/8473 under the new tiers are **UNVERIFIED**.
- **Excise on laptops:** a 5% excise was introduced in FY 2081/82 (https://www.gadgetbytenepal.com/5-excise-duty-on-laptops, May 2024, checked 2026-12). Whether it still applies after the 2083/84 excise rationalisation is **UNVERIFIED**. Desktop workstations and GPUs are not laptops.
- **Educational or research duty exemptions:** **UNVERIFIED.** Ask a customs agent whether the college qualifies under any education-sector concession or Ministry of Education recommendation letter.
- **Planning multiplier, if the college imports directly:**
  - Landed cost ≈ CIF × 1.05 (duty) × 1.13 (VAT) ≈ **CIF × 1.19**, plus clearing-agent fees and courier/freight. I assume freight at 2–5% of value (**UNVERIFIED**).
  - VAT is a real cost if the college is not VAT-registered. Education services are generally VAT-exempt, so input VAT is likely unrecoverable (**UNVERIFIED**).
  - **Worked example:** an RTX PRO 6000 Max-Q at $13,000 + $400 freight gives $13,400 × 1.1865 ≈ **$15,900 ≈ NPR 2.36 million**.
  - **Tier 2 workstation landed:** ≈ $22,000 × 1.19 ≈ **$26,200 ≈ NPR 3.9 million** (≈ NPR 39 lakh) (**UNVERIFIED** estimate).

### 4.2 Availability and prices at Nepali resellers (NPR; USD at 148.4)

| Shop | Card | NPR price | ≈ USD | Stock | Source (checked 2026-12) |
|---|---|---|---|---|---|
| Bigbyte IT | PNY RTX 5060 Ti 16 GB | 158,000 | $1,065 | Sold out | https://bigbyte.com.np/graphic-cards/ |
| Bigbyte IT | PNY RTX 5070 Ti 16 GB (two SKUs) | 220,000 / 230,000 | $1,482 / $1,550 | Sold out | same |
| Bigbyte IT | PNY RTX 5080 16 GB | 325,000 | $2,190 | Sold out | same |
| Bigbyte IT | PNY RTX 5090 32 GB | 750,000 | $5,054 | Sold out | same |
| Bigbyte IT | MSI RTX 5090 Gaming Trio OC | "Inquire" | – | – | same |
| Mission Technologies | PNY RTX 5090 32 GB Triple Fan OC | 750,000 | $5,054 | Out of stock. "Official warranty", 0% EMI | https://missiontechnologies.com.np/products/pny-geforce-rtx-5090-32gb-triple-fan-oc-graphics-card |
| Mudita Store | PNY RTX 5060 Ti 16 GB | 164,999 | $1,112 | Out of stock. 2-yr warranty | https://mudita.com.np/ (graphics-card listing) |
| Mudita Store | MSI RTX 5090 Ventus 3X OC | 549,999 (regular 620,000) | $3,706 | "In stock" per search excerpt only | https://mudita.com.np/msi-geforce-rtx-5090-32gb-ventus-3x-oc-graphics-card-price-nepal.html (**UNVERIFIED**: page redirected to a category list when fetched) |
| Hukut | Gigabyte RTX 5090 (incl. AORUS Master) | 399,999–429,999 | $2,695–2,898 | "Available soon". 1-yr warranty | search excerpt, https://hukut.com/gigabyte-geforce-rtx-5090-aorus-master-32g. **UNVERIFIED**: likely a stale 2025 price |
| GadgetByte Nepal (price guide) | RTX 5090 / RTX 5080 "starting" | 620,000 / 242,000 | $4,178 / $1,631 | Guide updated 25 Jun 2026 | https://gadgetbytenepal.com/nvidia-rtx-5090-price-nepal/, https://gadgetbytenepal.com/nvidia-rtx-5080-price-nepal/ |

**Observations:**
- High-VRAM consumer cards are listed in Nepal but **mostly sold out**.
- Nepali list prices for the RTX 5090 are below current US street prices. This suggests the listings are stale and will be re-priced on restock (**UNVERIFIED** inference).
- **Workstation cards (RTX PRO 5000/6000):** I found **no** Nepali retailer listing or authorised distributor. Expect to import directly or through a system integrator. Possible routes:
  - Indian resellers: an RTX PRO 6000 is listed at about ₹15,00,500 (search excerpt, https://mdcomputers.in/product/nvidia-rtx-pro-6000-workstation-gpu-900-2g153-0000-000, **UNVERIFIED**, fetch blocked).
  - Singapore or US distributors.
  - Dell/HP/Lenovo workstation channels in Nepal (**UNVERIFIED**, ask local Dell/HP partners for a quote on a Precision/Z-series with an RTX PRO 6000).

### 4.3 Warranty

- **Nepali retail cards:** 1–3 years. Mudita lists 1–3 yr by SKU, Hukut lists 1 yr, Mission Technologies says "official warranty" (links above, checked 2026-12).
- **Directly imported workstation cards:** warranty RMA usually means shipping the card back to the country of purchase. Budget 3–6 weeks of downtime per incident (**UNVERIFIED**).
- **Mitigation:** buy through a vendor with in-country support (a Dell/HP/Lenovo partner) or keep a spare 16 GB card for continuity.

### 4.4 Electricity tariff (NEA) and VAT

- **NEA non-commercial, low voltage 400/230 V:**
  - **Demand charge:** NPR 215 per kVA per month.
  - **Energy charge:** NPR 12.00 per kWh.
  - At 11 kV: NPR 240/kVA/month and NPR 11.40/kWh.
  - Source: ERC long-run marginal cost report quoting the NEA 2025 tariff (search excerpt, https://erc.gov.np/download-notice-file/Notices-202608111700447318.pdf, checked 2026-12). Corroborated by a 2026 Wiley paper (https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/enc2.70030).
- **If the college is billed as commercial instead:** NPR 325/kVA + NPR 11.20/kWh (calculator site, https://nepalinfospot.com/tools/electricity-bill, **UNVERIFIED**).
- **Which category the college falls in is UNVERIFIED.** Check the college's NEA bill.
- **VAT on electricity:** from 17 Jul 2026, institutional and other non-domestic consumers pay **13% VAT on the full bill** (Kathmandu Post, 18 Jul 2026, https://kathmandupost.com/money/2026/07/18/households-using-over-50-electricity-units-to-pay-five-percent-vat-others-face-13-percent, checked 2026-12).
- **Effective marginal energy price used below:** 12.00 × 1.13 = **NPR 13.56/kWh ≈ $0.091/kWh**.

### 4.5 Load-shedding and backup

- **Supply outlook:**
  - In September 2026, NEA ruled out winter load-shedding despite losing Trishuli-basin generation (https://kathmandupost.com/money/2026/09/23/nea-working-on-winter-power-management, checked 2026-12).
  - An October 2026 column reported the grid about 1,000 MW short, with about 300 MW cut to factories (https://kathmandupost.com/columns/2026/10/25/will-nepal-s-lights-stay-on-at-7pm-in-the-winter, checked 2026-12).
  - Scheduled maintenance outages continue in Kathmandu and Lalitpur, e.g., the 4 Dec 2026 notice (https://www.spotlightnepal.com/2026/12/04/electricity-supply-be-disrupted-various-areas-kathmandu-and-lalitpur/, checked 2026-12).
- **Implications:**
  - Expect short outages and voltage fluctuation rather than scheduled daily load-shedding (**UNVERIFIED** characterisation).
  - Use an **online double-conversion UPS**, which gives clean power and protects the 1,600 W PSU and GPU from sags and surges.
  - Configure **NUT/apcupsd auto-shutdown**. Training jobs must checkpoint at least every 30 minutes.
  - Size UPS runtime to cover generator changeover, about 15–20 minutes, rather than long outages.
  - Connect the server-room circuit to the campus generator via an ATS if one exists.
  - Install surge protection (SPD) on the distribution board.
  - Provide AC cooling on the backup circuit. A GPU box running under load with the AC off will thermal-throttle.

---

## 5. Operating cost per year

**Assumptions (UNVERIFIED):**
- Machine on 24/7.
- "Realistic" utilisation: 50% of hours at full load and 50% idle.
- Cooling overhead factor of 1.3 for a single workstation in an air-conditioned room, and 1.4 for a server room.
- Energy at NPR 13.56/kWh incl. VAT; USD at 148.4.

| System | Load / idle draw (UNVERIFIED) | Avg W | kWh/yr | Energy cost incl. VAT | With cooling overhead | Demand charge (extra kVA × 215 × 12) |
|---|---|---|---|---|---|---|
| (a) Entry (RTX 5070 Ti) | 450 W / 80 W | 265 | 2,321 | NPR 31,470 ≈ $212 | ≈ $276 | ~0.5 kVA → NPR 1,290 ≈ $9 |
| (b) Tier 2 (PRO 6000 Max-Q) | 500 W / 100 W | 300 | 2,628 | NPR 35,640 ≈ $240 | ≈ $312 | ~0.6 kVA → NPR 1,550 ≈ $10 |
| (b) Worst case: 24/7 at full load | 500 W | 500 | 4,380 | NPR 59,390 ≈ $400 | ≈ $520 | – |
| (b′) With 600 W Workstation Ed. | 800 W / 100 W | 450 | 3,942 | NPR 53,450 ≈ $360 | ≈ $468 | ~1 kVA → $17 |
| (c) Tier 3, 4× PRO 6000 Server | 3,100 W / 600 W | 1,850 | 16,206 | NPR 219,750 ≈ $1,481 | ≈ $2,074 | ~4 kVA → NPR 10,320 ≈ $70 |

**Maintenance and other recurring costs (UNVERIFIED estimates):**
- **UPS batteries:** replace every 3–5 years. About $300–800 for a 3 kVA bank, $2,000–4,000 for 10 kVA. This annualises to about $100–200/yr for Tier 2.
- **Spares and consumables:** fans, filters, thermal paste, a spare NVMe and a spare 16 GB GPU for continuity. About $200–400/yr.
- **Extended warranty:** if bought through a Dell/HP/Lenovo partner, typically 5–10% of hardware price per year after year 3.
- **Administration (the largest real cost):** about 0.2–0.3 FTE sysadmin or ML-engineer time for user accounts, driver/CUDA updates, Slurm/JupyterHub, backups and security patches.
- **Generator diesel during outages:** depends on outage hours.

**Rough annual OPEX:**

| Tier | Electricity incl. cooling | Maintenance, spares, batteries | Total, excluding staff |
|---|---|---|---|
| Tier 2 | ≈ $300–500 | ≈ $500–800 | **≈ $800–1,300/yr** |
| Tier 3 | ≈ $2,100 | ≈ $3,000–6,000 | **≈ $5,000–8,000/yr** |

---

## 6. Sharing one workstation among 30+ students

### 6.1 Software stack options

1. **JupyterHub on the workstation** (The Littlest JupyterHub for a single server, https://tljh.jupyter.org, or JupyterHub + DockerSpawner).
   - Each student gets a container with per-user CPU/RAM limits.
   - GPU access is assigned per container (a specific MIG instance, or the shared GPU).
   - Authenticate with the college Google or LDAP account.
   - **UNVERIFIED:** standard deployment practice. I did not fetch these docs this session.
2. **Slurm for batch jobs.**
   - Students submit `sbatch` scripts for training and fine-tuning. Queues enforce fairness through limits and priority.
   - Slurm's generic resources (GRES) support whole GPUs, **MIG devices**, and GPU sharing via **shards** and **CUDA MPS**: https://slurm.schedmd.com/gres.html. The page timed out when I fetched it, so this is **UNVERIFIED** this session, though it is long-standing Slurm functionality.
3. **MIG (hardware partitioning).** RTX PRO 6000 Blackwell only, not GeForce.
   - Up to **4 isolated instances** per card, each with its own memory and fault isolation.
   - Requires driver R580 ≥ 580.82.07 (NVIDIA MIG user guide, https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html, checked 2026-12).
   - Forum reports say VBIOS ≥ 98.02.55 is also needed (https://forums.developer.nvidia.com/t/mig-support-on-rtx-pro-6000-blackwell/334906, checked 2026-12).
   - Example layouts: 4×24 GB during teaching hours; 1×96 GB at night for 70B or 14B-LoRA jobs.
   - Re-partitioning needs an idle GPU, so do it from a scheduled cron or Slurm maintenance window (**UNVERIFIED** operational detail).
4. **Time-slicing.** Works on any NVIDIA GPU, including the RTX 5090.
   - Several processes take turns on one GPU.
   - "There is no memory or fault-isolation between replicas" (NVIDIA GPU Operator docs, https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-sharing.html, checked 2026-12).
   - One student's out-of-memory error or memory hog can affect others. Acceptable for light notebook work only.
5. **A shared LLM inference endpoint instead of per-student models.**
   - Run one vLLM (or Ollama) server with an OpenAI-compatible API, hosting e.g. a 14B–32B model plus an embedding model.
   - Students' RAG and agent projects call it like a cloud API.
   - Continuous batching serves many users from one copy of the weights. For scale, DGX Spark reached 368 tok/s aggregate at batch 32 on an 8B model despite only 273 GB/s bandwidth; a PRO 6000 has 6.5× the bandwidth (LMSYS, §1.1).
   - This also covers many of the ~100 "API" projects at zero marginal cost.

### 6.2 Practical capacity of the recommended Tier 2 box (UNVERIFIED planning estimates)

**Supply of GPU time:**
- 8,760 h/yr × ~70% availability (maintenance, outages) ≈ **6,100 full-GPU hours**.
- With 4 MIG slices, that is ≈ **24,000 slice-hours** per year.

**Demand estimate:**
- 30 DL projects × ~40 slice-hours ≈ 1,200.
- MSAI and research fine-tuning: ~20 QLoRA/LoRA projects × ~50 full-GPU hours ≈ 1,000 GPU-h.
- Lab sessions: ~100–150 students × ~10 slice-hours ≈ 1,500.
- Shared inference endpoint: 1 slice permanently ≈ 6,100 slice-hours.
- Total ≈ 10,000–12,000 slice-hours/yr, about **40–50% utilisation**. Annual capacity is sufficient.
- The real constraint is **deadline peaks**: end of semester and thesis season. Handle peaks with Slurm fair-share, per-user GPU-hour quotas and job time limits (e.g., 12 h).

**A typical day:**
- Slice 1: shared vLLM endpoint (e.g., Qwen 14B Q8 or a 32B 4-bit model, ~20–24 GB).
- Slices 2–4: JupyterHub and Slurm interactive and batch jobs. 3 concurrent heavy users, plus many light CPU-only notebook users.
- Overnight: un-partition to 1×96 GB for 70B inference experiments and 14B LoRA jobs.

**Concurrency:**
- Interactive: about 4 concurrent GPU users with isolation, or about 8–12 with time-slicing and light workloads.
- Shared LLM API: about 30+ concurrent student apps.
- **UNVERIFIED**: depends heavily on model size and context length.

**With the RTX 5090 fallback (no MIG):**
- 1 shared vLLM process + time-sliced Jupyter, or strictly serial Slurm jobs.
- Practical concurrency is about 2–4 interactive users.

### 6.3 Concurrent interactive users by GPU tier (vLLM planning estimates, UNVERIFIED)

"Concurrent interactive users" means logged-in classroom/app users sending intermittent prompts (~10–15% generating at the exact same instant), rather than simultaneous stress-test requests. Long-context RAG shrinks KV-cache slots; verify exact limits on campus with a vLLM benchmark load test (`10, 20, 40, 70` simulated users).

| GPU Tier | Shared vLLM capacity (interactive users) | JupyterHub / Slurm isolation | Notes |
|---|---|---|---|
| **Existing: RTX 4090 (24 GB, ~1 TB/s)** | **~15–25** on 8B (~700–1,000 tok/s ceiling, https://hivenet.com/); **~2–5** on 30B/32B Q4 | No MIG (time-slicing only) | Shared with video editing; off-hours portal use only |
| **Tier 1: 24 GB dedicated (RTX PRO 4000 24 GB / 4090-class)** *(or 16 GB RTX 5070 Ti)* | **~15–25** on 8B Q4/Q8 (16 GB carries one lab class; 24 GB fits Nemotron 3 Nano Q4 tightly) | No MIG; 1–2 heavy training jobs + shared endpoint | Combined with off-hours 4090 doubles 24 GB job capacity |
| **Tier 2 step-down: RTX 5090 (32 GB) / PRO 5000 (48 GB)** | **~35–60** on 8B or **Nemotron 3 Nano (30B-A3B)** Q4; **~10–15** on dense 32B Q4 | No MIG on 5090 (2–4 time-sliced users) | 1,792 GB/s bandwidth + 3B active MoE sustains smooth classroom streams |
| **Tier 2 middle: A100 80 GB PCIe (~2.0 TB/s)** | **~60–100+** on 8B–14B / Nemotron 3 Nano (~3,500+ tok/s on 8B, https://hivenet.com/); **~5–15** on 70B Q4 or Nemotron 3 Super Q4 | **MIG ×7** (e.g., 1×40 GB vLLM slice + 2–3 isolated student slices) | Passive server chassis required |
| **Tier 3 step-up: RTX PRO 6000 Max-Q (96 GB) / H200 NVL (141 GB)** | PRO 6000: **~60–100+** on 8B–32B / Nano, **~15–30** on Super Q4 / 70B Q4; H200 NVL (4.8 TB/s): **~100–200+** on 8B–32B, **~30–50+** on 70B / Super | **MIG ×4** (PRO 6000) / **MIG ×7** (H200 NVL) | PRO 6000 fits standard workstation + 3 kVA UPS; H200 needs server rack & cooling |

**Storage and data hygiene:**
- Per-user quotas, e.g., 50 GB home directories.
- A shared read-only model cache (Hugging Face cache on the 4 TB NVMe) so 30 students do not each download the same 15 GB model.
- Nightly backup of home directories to the HDD pair.

---

## 7. Recommendation summary

1. **Buy now:** one **Tier 2 workstation** built around an **RTX PRO 6000 Blackwell Max-Q 96 GB**.
   - Platform: Ryzen 9 9950X, 128 GB DDR5, 2+8 TB NVMe, 1600 W PSU, 10 GbE, 3 kVA online UPS.
   - Cost: ≈ **$22,000 US street**, ≈ **$26,000 / NPR 3.9 million landed in Nepal** (UNVERIFIED multiplier).
   - Covers every listed workload on one GPU: 70B inference at 4-bit and 8-bit, 7B–14B QLoRA and LoRA, course DL. MIG ×4 gives isolated slices for students.
2. If the PRO 6000 cannot be sourced at ≤ $14k or the budget is lower, use the **RTX 5090 32 GB** variant (≈ $14k). Accept the loss of 70B and MIG.
3. Use the **shared vLLM endpoint + JupyterHub + Slurm** stack from day one. Track GPU-hours to build the evidence base for Tier 3.
4. **Defer Tier 3** (≈ $100–130k) to FY 2027/28. DRAM and GPU pricing is forecast to stabilise in late 2027 (TrendForce via notebookcheck, §0).
5. **Before purchase:**
   - Get written quotes from at least two importers or system integrators, plus a customs agent's ruling on the HS code and duty under the 2083/84 tariff.
   - Confirm the college's NEA tariff category.
   - Confirm warranty and RMA logistics.
