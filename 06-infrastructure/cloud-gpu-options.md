> **Research note, checked 2026-12.** Compiled by AI-assisted web research on 2026-12-10. Every price carries its source and date inline; items marked UNVERIFIED need confirmation before any purchase or budget commitment. Prices are moving quickly in late 2026, so re-check before use. Summary and recommendation: `06-infrastructure/compute-recommendation.md`.

# Cloud GPU and Free Notebook Options for a Kathmandu College AI Center

Research date: 2026-12-10. Every price and limit below is tagged with its source and "checked 2026-12". **UNVERIFIED** marks anything I could not confirm on the provider's own page: secondary sources only, conflicting sources, or my own assumption. Prices are USD and exclude tax unless stated. GPU-cloud prices change weekly, so re-check them before you commit a budget.

---

## 1. Free and low-cost notebook tiers

| Service | GPU | Limits | Cost | Nepal availability / notes | Source (checked 2026-12) |
|---|---|---|---|---|---|
| **Google Colab (free)** | Not published. Users report a T4 (**UNVERIFIED**) | Sessions run "at most 12 hours." Limits are "dynamic" and GPUs are "heavily restricted" on free. No quota is published. | Free | Works with a Google account. Not reliable for long training runs. | https://research.google.com/colaboratory/faq.html |
| **Colab Pay-As-You-Go / Pro / Pro+** | T4, L4, A100 (also a G4 per one source) | Pro: 100 compute units (CU)/month. Pro+: 500 CU/month (one source says 600) and up to 24 h background execution. Approximate burn rates: T4 about 1.15–1.19 CU/h, L4 about 1.71–1.94 CU/h, A100 about 5.4 CU/h. | Pro $9.99/mo, Pro+ $49.99/mo, PAYG $9.99 per 100 CU (about $0.10/CU) (**UNVERIFIED**: secondary sources; Google's pricing page did not render) | Google says paid Colab benefits apply only "in countries where Colab offers its paid option." I could not confirm that Nepal is on that list (**UNVERIFIED**). Nepal does appear on Google AI Pro purchase-location tables. | https://aiagentskit.com/blog/google-colab-free-vs-paid-google-ai-plans/ ; https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/ (rates checked Mar 2026) ; https://flaviocopes.com/google-colab ; https://developers.google.com/gemini-code-assist/resources/locations-pro-ultra |
| **Colab Pro for Education** | as Pro | One free year | Free | **US institutions only.** Reported closed to new signups in 2026 (**UNVERIFIED** closure). **Not available to Nepal.** | https://blog.google/outreach-initiatives/education/colab-higher-education/ ; https://gpuperhour.com/blog/free-cloud-gpus-and-credits |
| **Kaggle Notebooks** | P100 16 GB or 2× T4 (32 GB total); TPU | About 30 GPU-h/week, shown in account settings (users report 30–41). TPU about 20 h/week. Session limit 12 h for CPU/GPU and 9 h for TPU. Phone verification required for GPU and internet access. Linking Colab Pro or Pro+ reportedly adds 15 or 30 GPU-h/week. | Free | Works from Nepal. Kaggle does not publish the weekly quota in its docs, so **UNVERIFIED** (secondary sources only). | https://gpuperhour.com/blog/free-cloud-gpus-and-credits ; https://aicreditmart.com/ai-credits-providers/kaggle-free-gpu-tpu-30-hours-week-access-guide-2026/ |
| **Lightning AI (Free plan)** | T4, L4, L40S, A100, H100, H200 (paid from credits) | 40 free credits/month (240 if billed annually). Up to 2 concurrent single-GPU Studios. A100/H100/H200 sessions capped at 4 h; T4/L4/L40S sessions unlimited. 1 free CPU Studio (restart every 4 h). 50 GB storage. | $0. Pay-as-you-go T4 $0.55/h, L4 $0.79/h, L40S $3.54/h, A100 40 GB $2.19/h, H100 $5.45/h. Pro $50/mo, or about $20/mo with academic pricing (60% off). | Assumes 1 credit is about $1 (**UNVERIFIED**). Country availability not stated (**UNVERIFIED**). | https://lightning.ai/pricing |
| **Hugging Face ZeroGPU** | Half (48 GB) or full (96 GB) RTX PRO 6000 Blackwell | Daily quota: unauthenticated 2 min, free 5 min, PRO and Team 40 min, Enterprise 60 min. Gradio Spaces only, 60 s default per call. Free accounts can host 2 ZeroGPU Spaces (account at least 30 days old). PRO credit overage is $1 per 10 min. | Free; PRO is $9/mo (**UNVERIFIED** price, secondary) | Suited to demos and inference showcases, not training. | https://huggingface.co/docs/hub/spaces-zerogpu ; https://gpuperhour.com/blog/free-cloud-gpus-and-credits |
| **Paperspace Gradient Free** (DigitalOcean) | Quadro M4000 (8 GB) | 6 h auto-shutdown. 5 GB storage. Notebooks are public. | Free | Still documented in mid-2026, but reports say Paperspace is being folded into DigitalOcean. Status **UNVERIFIED**. The GPU is too old for LLM work. | https://paperspace.gitbook.io/gradient/more/instance-types/free-instances ; https://gpuperhour.com/blog/free-cloud-gpus-and-credits |
| **Amazon SageMaker Studio Lab** | (T4-class historically) | Existing users get 4 h/session and 4 h per 24 h | Free | **Closed to new customers** (effective 2026-07-30). | https://docs.aws.amazon.com/sagemaker/latest/dg/studio-lab-availability-change.html |
| **Modal (Starter)** | T4 to H100 (per-second billing) | $30/month free compute credits | $0 base | Works as a serverless Python platform, not notebooks. Also offers **academic credits of up to $10k**; see §3. | https://modal.com/pricing |

**Summary:** Kaggle (about 30 h/week of 2×T4 per student) is the most dependable free tier. Colab free is a useful but unpredictable supplement. Lightning AI's 40 free credits/month adds roughly 50 L4-hours per account (assuming 1 credit = $1, **UNVERIFIED**). None of these free tiers can comfortably fine-tune a 14B model with QLoRA. Kaggle's 2×T4 (32 GB) can handle 7B QLoRA with care.

---

## 2. On-demand GPU rental (USD per GPU-hour)

### 2a. Specialist and marketplace clouds

| Provider | T4 / L4 | A10 / A40 / A6000 class | L40S | A100 40 GB | A100 80 GB | H100 | Billing / minimum | Source (checked 2026-12) |
|---|---|---|---|---|---|---|---|---|
| **RunPod**, Community / Secure | L4 $0.44 / $0.69 | A40 $0.35 / $0.59; RTX A6000 $0.33 / $0.69 | $0.79 / $1.09 | – | PCIe $1.19 / $2.09; SXM $1.39 / $2.19 | PCIe $1.99 / $2.89; SXM $2.69 / $4.39 | Per-second billing, no commitment. Minimum card deposit $10; Stripe recommends at least $100 for prepaid cards. Crypto accepted. | https://www.runpod.io/pricing ; https://docs.runpod.io/accounts-billing/manage-payment-cards ; https://www.runpod.io/blog/manage-runpod-account-funding |
| **Vast.ai** (marketplace; floor / median on 2026-11-16) | L4 $0.10 / $0.33 | RTX 3090 $0.09 / $0.20; RTX 4090 $0.27 / $0.50; RTX 5090 $0.37 / $0.63 | $0.47 / $0.80 | A100 PCIe $0.39 / $0.73 (memory size not split) | A100 SXM4 $0.35 / $0.84 | H100 SXM $1.73 / $1.93 | Per-second billing, prepaid credits. Card via Stripe or crypto. At a zero balance, instances **and data are destroyed**. Host reliability varies. | https://vast.ai/pricing (live) ; snapshot via https://markaicode.com/pricing/vast-ai-pricing/ (**secondary**) ; https://docs.vast.ai/billing |
| **Lambda** | – | A10 $1.29; A6000 $1.09 | – | $1.99 | $3.19 (8× HGX only) | 1× SXM $4.89; PCIe $3.79 | Billing granularity not stated (**UNVERIFIED**) | https://lambda.com/pricing |
| **Jarvislabs** (on-demand / spot) | L4 $0.44 / $0.29 | A30 $0.41 / $0.29; RTX PRO 6000 96 GB $2.19 / $1.15 | – | $0.89 / $0.79 | $1.49 / $0.89 | H100 SXM $3.49 / $1.54 | Per-second billing, pause and resume. India-based, bills in USD outside India. Minimum top-up not stated. | https://jarvislabs.ai/pricing |
| **Modal** | T4 $0.54; L4 $0.74 | A10 $0.99 | $1.99 | $2.19 | $2.69 | H100 $4.29 | Per-second billing. $30/month free on Starter. | https://modal.com/pricing (per-second rates × 3600) |
| **TensorDock** (marketplace) | – | RTX 4090 about $0.35 | – | – | PCIe about $1.50; SXM about $1.80 | H100 SXM about $2.25 | Pricing page reportedly 404s and prices are stale: **UNVERIFIED**. tensordock.com/pricing timed out when I fetched it. | https://tensordock.com/cloud-gpus ; https://www.spheron.network/blog/tensordock-pricing-2026/ |
| **Together AI** | – | – | – | – | – | Cluster H100 $3.99 on-demand, $2.00 preemptible | Clusters only, so not a good fit for single-GPU student jobs. **Managed fine-tuning of models up to 16B is about $0.34–0.38 per 1M training tokens, with a $4 minimum per job.** | https://www.together.ai/pricing |

### 2b. Hyperscalers (on-demand, US regions)

| Provider / instance | GPU | On-demand $/h | Spot $/h | Source (checked 2026-12) |
|---|---|---|---|---|
| AWS g4dn.xlarge | 1× T4 | $0.526 | $0.258 | https://instances.vantage.sh/aws/ec2/g4dn.xlarge |
| AWS g6.xlarge | 1× L4 | $0.805 | $0.710 | https://instances.vantage.sh/aws/ec2/g6.xlarge |
| AWS g5.xlarge | 1× A10G | $1.006 | $0.858 | https://instances.vantage.sh/aws/ec2/g5.xlarge |
| AWS p4d.24xlarge | 8× A100 40 GB | $21.958 (about $2.74/GPU) | – | https://instances.vantage.sh/aws/ec2/p4d.24xlarge |
| AWS p5.48xlarge | 8× H100 | $55.04 (about $6.88/GPU) | – | https://instances.vantage.sh/aws/ec2/p5.48xlarge |
| GCP g2-standard-4 (us-central1) | 1× L4 | $0.7068 | $0.423 | https://gcloud-compute.com/g2-standard-4.html (third-party tracker) |
| GCP a2-highgpu-1g (us-central1) | 1× A100 40 GB | $3.6734 | $2.204 | https://gcloud-compute.com/a2-highgpu-1g.html |
| Azure NC24ads A100 v4 (East US) | 1× A100 80 GB | $3.673 | $0.679 | https://instances.vantage.sh/azure/vm/nc24ads-v4 |
| Azure billing | – | Billed per full minute of running time | – | https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ |

The Azure T4 and A10 sizes, the GCP H100 rate, and per-GPU H100 rates on AWS/GCP were not captured (**UNVERIFIED**). On new accounts, hyperscalers also usually require a GPU quota increase before any GPU instance will launch (**UNVERIFIED** for 2026 policy).

### 2c. Paying from Nepal (Nepali Visa/Mastercard)

- **Standard dollar card:** individuals can spend about **USD 500/year** on international goods and services under NRB rules. Some 2026 reports say this limit has been revised (**UNVERIFIED**). Sources: https://ictframe.com/?p=106865 ; https://www.gadgetbytenepal.com/global-ime-dollar-card-e-com-in-nepal (checked 2026-12).
- **IT prepaid card (NRB Unified Circular 2082):** Class A and national-level Class B banks may issue IT prepaid cards for IT, communication, and information-broadcasting services, with an annual limit of **USD 3,000** (USD 5,000 for IT exporters). A secondary blog says this explicitly covers AWS, GCP, and Azure payments. Whether the limit is per card or per institution is **UNVERIFIED**. Sources: https://www.b360nepal.com/detail/28246/can-federation-welcomes-nrb-directive-to-expand-foreign-currency-access-for-ict-sector ; https://ictframe.com/?p=113199 (checked 2026-12). A 2024 rule allowing companies up to $25,000/month for outsourced services may also apply, but whether it is still current is **UNVERIFIED** (https://kathmandupost.com/29/2024/08/02/awash-with-foreign-cash-nepal-s-central-bank-relaxes-exchange-rules).
- **Crypto is illegal in Nepal.** Do **not** use the crypto top-up options that RunPod and Vast offer. Source: https://kathmandupost.com/money/2026/06/09/imf-flags-rising-crypto-adoption-in-nepal-despite-ban-urges-close-monitoring (checked 2026-12).
- **Card declines:** Stripe-based providers (RunPod, Vast) may decline international or prepaid cards. RunPod says only the issuing bank can explain a decline (https://docs.runpod.io/accounts-billing/manage-payment-cards). I found no Nepal-specific reports either way (**UNVERIFIED**). **Recommendation:** have the college obtain an institutional IT prepaid card, make one small test deposit per provider ($10 on RunPod), then pre-fund the account in larger blocks.
- **Prepaid credit models fit the card limit well.** RunPod, Vast, and Jarvislabs all run on prepaid balances, so the center can cap spending at the card's annual limit. Hyperscalers bill in arrears, which risks charges going over a capped card.

---

## 3. Academic cloud and GPU-credit programs

| Program | Benefit | Eligibility | Nepal? | How to apply | Source (checked 2026-12) |
|---|---|---|---|---|---|
| **AWS Cloud Credit for Research** | Promotional credits. Students may request up to **$5,000**. No stated cap for faculty and staff. | Faculty, research staff, and graduate or PhD students at accredited research institutions. Requires an institutional email and an AWS account. Projects must be finite (no general lab funding). | Open worldwide **except greater China**. India is administered separately by AISPL. Nepal is **not excluded** and is likely eligible (**UNVERIFIED** in practice). | Create an AWS account, then "Apply now." Review reportedly takes 90–120 days. | https://aws.amazon.com/research-credits/faq/ ; https://aws.amazon.com/government-education/research-and-technical-computing/cloud-credit-for-research/ |
| **AWS Educate / AWS Academy** | Learning platforms (curriculum and labs). **No GPU credits** in 2026. AWS Student Rewards offers $30 credit, a certification voucher, and Skill Builder access. | Students; Academy requires institution membership | Country list **UNVERIFIED** | aws.amazon.com/education | https://builder.aws.com/content/3J0F6sCj6NWuOC3jqP6ZYMRyxrc/aws-educate-and-free-credit-programs-for-students-whats-actually-available-in-2026 ; https://www.aboutamazon.com/md/news/aws/aws-student-rewards-free-cloud-ai-training |
| **Google Cloud research credits** | Faculty and postdocs: one award up to **$5,000**. PhD students: up to $1,000 per year. | Faculty, postdocs, and PhD students only. **Master's students are not eligible.** | **Nepal is NOT on the eligible-country list.** Use the "Express Interest" form. | edu.google.com/programs/credits/research | https://support.google.com/google-cloud-higher-ed/answer/10324705 |
| **Microsoft Azure for Students** | **$100 credit** for 12 months, renewable yearly. No credit card required. | Full-time university students who sign up with a school email | Country list not published (**UNVERIFIED** for Nepal). Nepal appears in other Azure offer tables. Whether GPU VMs can run on this offer is **UNVERIFIED** (student subscriptions often have zero GPU quota). | azure.microsoft.com/free/students | https://azure.microsoft.com/en-us/free/students/ |
| **Azure for Research** | Not found as a current program (**UNVERIFIED**; it appears to have been retired) | – | – | – | – |
| **NVIDIA Academic Grant Program** | Up to **30,000 H100-hours** or equivalent (max 8 concurrent GPUs; expires 6 months after award), or hardware | **Full-time faculty at institutions that award research degrees to PhD students.** PhD students cannot apply directly. | Submissions accepted worldwide, but a college without a PhD program is **likely ineligible**. NVIDIA's UK page said the program was not accepting applications. Vanderbilt lists a cycle opening 2026-10-01. Status **UNVERIFIED**. | nvidia.com/en-us/industries/higher-education-research/academic-grant-program | https://www.nvidia.com/en-us/industries/higher-education-research/academic-grant-program.md ; https://www.vanderbilt.edu/cttc/nvidia-academic-grant-program-ai-training-and-model-development/ |
| **Oracle for Research** | $1,000 Cloud Starter Award, plus larger Project Awards | Researchers at accredited institutions. "Subject to regional restrictions." | **UNVERIFIED**. One listing showed a 2026-03-31 deadline (passed). | go.oracle.com/research-cloud-starter-award | https://go.oracle.com/research-cloud-starter-award ; https://grantedai.com/grants/oracle-for-research-project-award-application-oracle-db6e0882 |
| **Modal academic credits** | Up to **$10,000** compute credits | Graduate students, labs, researchers | Not country-restricted on the page (**UNVERIFIED**) | modal.com/pricing ("academics") | https://modal.com/pricing |
| **Lightning AI academic pricing** | Pro plan about 60% off (about $20/month) | Academics | **UNVERIFIED** | lightning.ai/pricing | https://lightning.ai/pricing |

**Most realistic for this college:** AWS Cloud Credit for Research (faculty-led MSAI research projects, or student requests up to $5k), Modal academic credits (up to $10k), Azure for Students ($100 per student, but GPU access is doubtful), and Lightning AI free and academic tiers. Google research credits and the NVIDIA grant are effectively closed to the college: Nepal is not on Google's list, and NVIDIA requires a PhD-granting institution.

---

## 4. Cost model

### Workload A: 30 deep-learning projects/year at 20–40 GPU-h each on L4/A10-class
GPU-hours = 30 × 20 = **600 h** (low), 30 × 30 = **900 h** (mid), 30 × 40 = **1,200 h** (high).

| Provider (rate) | 600 h | 900 h | 1,200 h |
|---|---|---|---|
| Vast.ai L4 median $0.33 | $198 | $297 | $396 |
| RunPod Community RTX A6000 $0.33 (48 GB) | $198 | $297 | $396 |
| RunPod Community A40 $0.35 | $210 | $315 | $420 |
| RunPod Community L4 $0.44 / Jarvislabs L4 $0.44 | $264 | $396 | $528 |
| Modal L4 $0.74 | $444 | $666 | $888 |
| AWS g6.xlarge L4 $0.805 | $483 | $724.50 | $966 |
| AWS g5.xlarge A10G $1.006 | $603.60 | $905.40 | $1,207.20 |

Arithmetic example: 900 h × $0.44 = $396.

### Workload B: MSAI QLoRA fine-tuning, 10 projects × 50 A100-h = **500 A100-h**

| Provider (rate) | 500 h |
|---|---|
| Vast.ai A100 PCIe median $0.73 | $365 |
| Jarvislabs A100 40 GB $0.89 | $445 (40 GB is enough for 7B–14B QLoRA) |
| RunPod Community A100 PCIe 80 GB $1.19 | $595 |
| Jarvislabs A100 80 GB $1.49 | $745 |
| Lambda A100 40 GB $1.99 | $995 |
| RunPod Secure A100 PCIe 80 GB $2.09 | $1,045 |
| Modal A100 80 GB $2.69 | $1,345 |
| Azure NC24ads A100 v4 $3.673 | $1,836.50 |
| GCP a2-highgpu-1g $3.6734 | $1,836.70 |

Arithmetic example: 500 × $1.19 = $595.

Two alternatives:
- **48 GB cards.** QLoRA on 7B–14B models (4-bit weights: about 4–9 GB plus activations) fits on a 48 GB A6000 or L40S. Assume the A6000 is 1.5–2× slower than an A100 (**assumption, UNVERIFIED**). Then 750–1,000 h × $0.33 = **$247.50–$330**.
- **Managed fine-tuning.** Together AI charges about $0.34 per 1M tokens for models up to 16B. A run of 10M tokens × 3 epochs = 30M tokens costs about $10.20 per run, but only for the models Together supports.

### Combined annual estimate

| Scenario | Workload A (900 h) | Workload B (500 h) | +20% overhead (storage, idle, failed runs; **assumption**) | **Total/yr** |
|---|---|---|---|---|
| Cheapest marketplace (Vast) | $297 | $365 | $132.40 | **≈ $794** |
| Cheapest reliable (RunPod Community L4 + A100) | $396 | $595 | $198.20 | **≈ $1,189** |
| Reliable plus secure (RunPod Secure L4 $0.69 + A100 $2.09) | $621 | $1,045 | $333.20 | **≈ $1,999** |
| Hyperscaler (AWS g6 + Azure A100) | $724.50 | $1,836.50 | $512.20 | **≈ $3,073** |

The "cheapest reliable" case (about $1,200/yr) fits within the **USD 3,000/year NRB IT prepaid-card limit**. The hyperscaler case does not.

---

## 5. Break-even: buying a workstation vs. renting

### Assumptions (all **UNVERIFIED** estimates unless a source is given)
- **Hardware prices are inflated in late 2026.** RTX 5090 street price was about $6,000–9,400 in the US in Nov 2026 (https://www.techspot.com/news/110765-5000-rtx-5090-new-reports-warn-steep-gpu.html). A used RTX 4090 runs about $2,100–3,400 and a used RTX 3090 about $1,300–1,650 (https://gpupoet.com/gpu/learn/price/december-2026/nvidia-geforce-rtx-3090 ; https://openclawdc.com/blog/how-to-buy-a-used-rtx-4090-safely/). The RTX PRO 6000 is about $16,000 (https://engadget.com/2265946/why-most-powerful-nvidia-gpu-rarely-sold-to-consumers). Nepal import duty, VAT, and shipping are not included (**UNVERIFIED**; likely +20–40%).
- **Life and running costs:** 3-year useful life with straight-line depreciation. Maintenance, UPS, and repairs at 10% of purchase price per year.
- **Electricity:** about 0.6 kW at the wall under load. Average business tariff is about NPR 9.21/kWh (https://www.globalpetrolprices.com/Nepal/electricity_prices/, data Dec 2025), plus VAT. At an assumed rate of about NPR 140 per USD, that is about $0.066/kWh, so **≈ $0.04/h** while running.
- **Break-even formula:** annual fixed cost F = C/3 + 0.10·C. Break-even hours H = F ÷ (cloud rate − $0.04).

### Results

| Workstation (C) | Rough configuration | F ($/yr) | Compared with | H (GPU-h/yr) | Utilization of 8,760 h |
|---|---|---|---|---|---|
| $3,000 | Used RTX 3090 (24 GB) build | $1,300 | RunPod L4 $0.44 | 1,300 / 0.40 = **3,250** | 37% |
| $3,000 | same | $1,300 | A6000 / A40 community $0.33–0.35 | 1,300 / 0.29 = **≈4,480** | 51% |
| $5,000 | Used RTX 4090 or 2× 3090 (48 GB) | $2,167 | RunPod L4 $0.44 | 2,167 / 0.40 = **≈5,420** | 62% |
| $10,000 | RTX 5090 (32 GB) build at current prices | $4,333 | RunPod A100 80 GB $1.19 (for QLoRA) | 4,333 / 1.15 = **≈3,770** | 43% |
| $10,000 | same | $4,333 | Vast A100 median $0.73 | 4,333 / 0.69 = **≈6,280** | 72% |

### Guidance
- **Projected demand is about 1,400 GPU-h/yr** (900 + 500), well below every break-even point above (about 3,250–6,300 h/yr). **At this volume, renting is cheaper by roughly 2–4×.**
- **Buying starts to pay off** once sustained demand reaches roughly **3,500–5,000 GPU-h/yr on one card**, which means the GPU is busy about 40–60% of every hour, all year. That would take, for example, the whole MSAI cohort plus coursework labs plus continuous inference serving.
- **Non-cost reasons may still justify a modest box** (for example, a $3,000 used-3090 build):
  - always-on local inference for teaching demos;
  - students who cannot get a dollar card;
  - data that must not leave the campus;
  - immunity to card or forex limits.

---

## 6. Separate CPU VPS (for agentic apps, n8n, LiteLLM & portal gateway)

Checked 2026-12. Keep non-GPU orchestration off the physical GPU server and separate from cloud GPU rentals:

| Provider / option | Spec | Cost (checked 2026-12) | Best use | Sources |
|---|---|---|---|---|
| **Existing King's CPU server** | 2–4 vCPU, 4–8 GB RAM (`R-020`) | **$0** new hardware | Internal `n8n` automation, campus-only `LiteLLM` proxy, portal auth | `09-automation`, `R-020` |
| **Hetzner Cloud** (CX33 / CAX21) | 4 vCPU, 8 GB RAM, 80 GB NVMe, 20 TB | **~$7–11/mo** (€8.49–10.49/mo excl. VAT) | Low-cost student agentic app hosting, public webhook endpoints | https://www.hetzner.com/ , https://eucloudcost.com/ |
| **DigitalOcean / Linode** | 4 vCPU, 8 GB RAM, 160 GB SSD, 5 TB | **$48/mo** ($0.071–0.072/h) | Managed-feel cloud VPS for student agent backends & LiteLLM | https://www.digitalocean.com/ , https://www.akamai.com/ |
- **Caveats on buying:** budget for load-shedding and UPS, cooling, theft and insurance, no hardware warranty support in Nepal for grey-import cards (**UNVERIFIED**), and a single GPU creating a queueing bottleneck for 30 or more groups.
- **Revisit in 12 months.** If logged demand passes about 3,000 GPU-h/yr, or consumer GPU prices fall back toward MSRP (RTX 5090 launch MSRP was $1,999), buying becomes attractive.

---

## 6. Recommended cloud mix

1. **Free tier first (coursework and small projects).** Use Kaggle (2×T4, about 30 h/week per student, **UNVERIFIED** quota) as the default, with Colab free as backup. Each student or group can also use a Lightning AI free account (40 credits/month) and a Modal Starter account ($30/month).
2. **One centrally funded, prepaid rental account (about $1,200–2,000/yr).**
   - **RunPod Community** for L4/A40/A6000 project work ($0.33–0.44/h) and A100 80 GB QLoRA work ($1.19/h).
   - **RunPod Secure** ($2.09) or **Jarvislabs** (A100 40 GB $0.89, 80 GB $1.49) when a job needs reliability.
   - **Vast.ai** for the cheapest non-sensitive batch jobs.
   - Fund everything through the college's **NRB IT prepaid card (USD 3,000/yr)**. Never use crypto.
3. **Apply for credits.** Have a faculty member lead an **AWS Cloud Credit for Research** application for MSAI research, and apply for **Modal academic credits** (up to $10k). Have MSAI students claim **Azure for Students** ($100 each; GPU access not guaranteed).
4. **Avoid hyperscalers for routine work.** They cost 2–3× the specialist clouds for the same GPU. Use them only to spend credits.
5. **Defer buying a workstation** until measured demand passes about 3,000–3,500 GPU-h/yr. Log GPU-hours per project in year 1 to decide.
