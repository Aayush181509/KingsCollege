> **Research note, checked 2026-12.** Compiled by AI-assisted web research on 2026-12-10. Every price carries its source and date inline; items marked UNVERIFIED need confirmation before any purchase or budget commitment. Prices are moving quickly in late 2026, so re-check before use. Summary and recommendation: `06-infrastructure/compute-recommendation.md`.

# Low-cost LLM API access for the college AI center (Kathmandu)

Research date: 2026-12-10. Every price and limit below carries its source URL and was checked 2026-12 unless marked UNVERIFIED. Prices are USD per 1 million tokens (MTok), standard (non-batch) tier, short-context prompts, unless noted. Prices change often (Gemini 3.6/3.8 Flash doubles on 2027-01-01), so recheck before you sign anything.

---

## 1. Model prices

### 1.1 Google Gemini API
Source: https://aistudio.google.com/docs/pricing (redirect from ai.google.dev/gemini-api/docs/pricing), checked 2026-12

| Model | Free tier? | Input | Output |
|---|---|---|---|
| gemini-2.5-flash-lite | Yes | $0.10 (text/img/video) | $0.40 |
| gemini-3.1-flash-lite | Yes | $0.25 | $1.50 |
| gemini-3.5-flash-lite | Yes | $0.30 | $2.50 |
| gemini-3-flash-preview | Yes | $0.50 | $3.00 |
| gemini-3.6-flash / gemini-3.8-flash | Yes | $0.75 until 2026-12-31, **$1.50 from 2027-01-01** | $3.75 until 2026-12-31, **$7.50 from 2027-01-01** |
| gemini-4-hydrogen | Yes | $1.50 | $7.50 |
| gemini-3.1-pro-preview | No | $2.00 (≤200k) | $12.00 (≤200k) |
| Gemma 4 (hosted) | Free only | free | free |

- **Free-tier data use:** the pricing page says free-tier usage "is used to improve products" and paid-tier usage is not (https://aistudio.google.com/docs/pricing, checked 2026-12). Don't send personal or confidential data through the free tier.
- **Free-tier rate limits:** the official rate-limits page (https://aistudio.google.com/docs/rate-limits, checked 2026-12) no longer publishes per-model free limits for Flash/Flash-Lite. It points to the per-project view in AI Studio (https://aistudio.google.com/rate-limit). Limits apply **per project, not per key**, and RPD resets at midnight Pacific. Third-party and forum reports: Gemini 3.8 Flash free ≈ 20 RPD / 5 RPM, Flash-Lite ≈ 15 RPM / ~500 RPD. **UNVERIFIED** (https://discuss.ai.google.dev/t/gemini-3-8-flash-free-tier-20-rpd-is-too-limited-for-practical-evaluation/180609 ; https://www.activepieces.com/blog/gemini-api-rate-limits-for-every-tier-in-2026.md).
- **Paid tiers** (same page): Tier 1 = billing set up plus ≥$5 prepaid, spend cap $250. Tier 2 = $100 paid, cap $2,000. Tier 3 = $1,000 paid, cap $20k–$100k+. Tier 1 also has a $10 per rolling 10-minute spend limit.

### 1.2 OpenAI
Source: https://developers.openai.com/api/docs/pricing, checked 2026-12

| Model | Input | Output |
|---|---|---|
| gpt-5-nano | $0.05 | $0.40 |
| gpt-6-luna | $0.10 | $0.50 |
| gpt-4o-mini | $0.15 | $0.60 |
| gpt-5.6-luna | $0.20 | $1.20 |
| gpt-5.4-nano | $0.20 | $1.25 |
| gpt-5-mini | $0.25 | $2.00 |
| gpt-5.4-mini | $0.75 | $4.50 |
| gpt-6.1-terra | $1.00 | $5.00 |
| gpt-6.2-sol | $2.00 | $10.00 |

There is no API free tier on that page. ChatGPT Business includes "up to $500 per month in API credits" for the workspace (https://openai.com/api/pricing/, checked 2026-12).

### 1.3 Anthropic Claude
Source: https://platform.claude.com/docs/en/about-claude/pricing, checked 2026-12

| Model | Input | Output | Batch (−50%) |
|---|---|---|---|
| Claude Haiku 5.5 (prompt ≤100k tokens) | $0.10 | $0.50 | $0.05 / $0.25 |
| Claude Haiku 5.5 (prompt >100k tokens) | $0.50 | $2.50 | $0.25 / $1.25 |
| Claude Haiku 4.5 | $1.00 | $5.00 | $0.50 / $2.50 |
| Claude Sonnet 5.5 | $2.00 | $10.00 | $1 / $5 |
| Claude Opus 5.5 | $4.00 | $20.00 | $2 / $10 |

- No free tier and no free credits. The minimum credit purchase is $5. "Academic and research discounts might be available" through sales (same page).
- Cache hits cost 0.1× the input price (0.05× on Sonnet/Opus 5.5).

### 1.4 DeepSeek
Source: https://api-docs.deepseek.com/quick_start/pricing, checked 2026-12

| Model | Period | Cache-hit input | Cache-miss input | Output |
|---|---|---|---|---|
| deepseek-flash (V4.1-Flash-1017) | Peak | $0.006 | $0.30 | $1.20 |
| | Off-peak | $0.003 | $0.15 | $0.60 |
| deepseek-v4-pro | Peak | $0.044 | $1.32 | $3.96 |
| | Off-peak | $0.022 | $0.66 | $1.98 |

Peak hours are 01:00–04:00 and 06:00–10:00 UTC on weekdays. In Nepal time (UTC+5:45) that is 06:45–09:45 and 11:45–15:45 NPT, which overlaps lab hours. Every other hour is off-peak at half price.

### 1.5 Qwen (Alibaba Cloud Model Studio, International/Singapore)
Source: https://www.alibabacloud.com/help/en/model-studio/model-pricing, checked 2026-12

| Model | Input (0–256k) | Output | New-user free quota |
|---|---|---|---|
| qwen-flash | $0.05 | $0.40 | 1M tokens (90 days) |
| qwen3.7-flash | $0.03 (≤32k) | $0.13 | none |
| qwen3.5-flash | $0.10 | $0.40 | 1M tokens |
| qwen3.8-flash | $0.15 | $0.47 | 1M tokens |
| qwen3.7-plus | $0.40 | $1.60 | 1M tokens |
| qwen4-max | $1.50 | $4.50 | 1M tokens |

The free quota is valid for 90 days from Model Studio activation, per model. The Global deployment is cheaper for some models (qwen3.8-flash costs $0.113 / $0.382).

### 1.6 Moonshot Kimi
The official pricing page (https://platform.kimi.ai/docs/pricing/chat-k3.md) did not render its tables. The secondary confirmations below are reported by search results and Together's price list:
- kimi-k3: $3.00 input, $0.30 cache hit, $15.00 output. The search summary quotes the official Kimi table. Also listed at https://www.together.ai/pricing (checked 2026-12).
- kimi-k3.1-pro: $2.00 / $10.00 ($0.20 cached) on Together (https://www.together.ai/pricing, checked 2026-12). The first-party price is **UNVERIFIED**.
- Kimi batch costs 60% of the standard price. K2 models closed to new users on 2026-10-31 and retire by the end of December 2026 (https://platform.kimi.ai/docs/pricing/chat, checked 2026-12).
- Kimi is **not low-cost** at these prices, so it is not recommended for the pool.

### 1.7 Zhipu GLM (Z.ai)
Source: https://docs.z.ai/guides/overview/pricing, checked 2026-12

| Model | Input | Output |
|---|---|---|
| GLM-4.7-Flash, GLM-4.5-Flash, GLM-4.6V-Flash | **Free** | **Free** |
| GLM-4.7-FlashX | $0.07 | $0.40 |
| GLM-5.3-Flash | $0.15 | $0.50 |
| GLM-4.5-Air | $0.20 | $1.10 |
| GLM-5.4 | $1.40 | $4.40 |

The page does not state rate limits for the free Flash models (**UNVERIFIED**).

### 1.8 MiniMax
Source: https://platform.minimax.io/docs/guides/pricing, checked 2026-12

| Model | Input | Output | Cache read |
|---|---|---|---|
| MiniMax-M3.1-Flash | $0.15 | $0.60 | $0.015 |
| MiniMax-M3 (≤512k, Standard) | $0.30 | $1.20 | $0.06 |
| MiniMax-M4 | $0.80 | $3.10 | $0.05 |

### 1.9 Mistral
Source: https://docs.mistral.ai/inference/pricing, checked 2026-12

| Model | Input | Output |
|---|---|---|
| Ministral 3 (3B / 8B / 14B) | $0.10 / $0.15 / $0.20 | same as input |
| Mistral Small 4 | $0.15 | $0.60 |
| Mistral Large 4 | $0.70 | $2.10 |

The pricing page lists no API free tier. The marketing page FAQ quotes Mistral Large at $0.5 / $1.5 (https://mistral.ai/pricing, checked 2026-12), which conflicts with the docs. Treat the docs figure as authoritative. Regional (EU) endpoints cost 10% more.

### 1.10 Open-weight models on fast-inference hosts
| Host | Model | Input | Output | Source (checked 2026-12) |
|---|---|---|---|---|
| Groq | openai/gpt-oss-20b | $0.17 | $0.36 | https://console.groq.com/docs/models |
| Groq | openai/gpt-oss-120b | $0.33 | $0.71 | https://console.groq.com/docs/models |
| Groq | llama-3.1-8b-instant, llama-3.3-70b-versatile | "Contact sales (Enterprise)" | | https://console.groq.com/docs/models |
| Together | Qwen3.8 Flash | $0.15 | $0.47 | https://www.together.ai/pricing |
| Together | GLM-5.3-Flash | $0.15 | $0.50 | https://www.together.ai/pricing |
| Together | DeepSeek V4.1 Flash | $0.30 | $1.20 | https://www.together.ai/pricing |
| Fireworks | gpt-oss-120b | $0.15 | $0.60 | https://fireworks.ai/pricing |
| Fireworks | DeepSeek V4.1 Flash | $0.30 | $1.20 | https://fireworks.ai/pricing |
| Cerebras | gpt-oss-120b | $0.35 | $0.75 | **UNVERIFIED** (third-party: https://claudelog.com/faqs/cerebras-api-pricing/). The official page did not render. |

- **Llama in late 2026:** Together and Fireworks list no serverless Llama chat model, and Groq has moved Llama to enterprise only. On **OpenRouter** (checked 2026-12, https://openrouter.ai/), Meta Llama remains available via aggregated hosts:
  - `meta-llama/llama-4-scout` (1.31M context): **$0.10 in / $0.30 out**
  - `meta-llama/llama-4-maverick` (524K context): **$0.35 in / $1.00 out** ($0.17 cached)
  - `meta-llama/llama-3.3-70b-instruct` (131K context): **~$0.13–0.59 in / $0.40–0.79 out** ($0.295 cached)
  For open-weight cheap tiers, Llama 4 Scout, gpt-oss, Nemotron, Qwen and GLM are now the practical choices.
- **Groq free/Developer limits:** the published base limits for gpt-oss-120b/20b and qwen3.8-27b are 30 RPM, 1K RPD, 8K TPM and 200K TPD (https://console.groq.com/docs/rate-limits, checked 2026-12). The page calls these the "Developer plan" base limits. Free-plan numbers are not shown (**UNVERIFIED**).
- **Cerebras:** adding a payment method gives a one-time $5 credit that expires after 30 days (https://www.cerebras.ai/pricing, checked 2026-12). Third-party sites disagree on whether the older 1M tokens/day free tier still exists (**UNVERIFIED**).

### 1.11 NVIDIA Nemotron (OpenRouter & NVIDIA endpoints)
Sources: https://openrouter.ai/ , https://costgoat.com/ (checked 2026-12)

| Model | Active / Total params | Input ($/MTok) | Output ($/MTok) | Notes |
|---|---|---|---|---|
| `nemotron-3.5-decision-8b:free`, `nemotron-3-nano-omni-30b-a3b-reasoning:free`, `nemotron-3.5-lightning:free`, `nemotron-3-ultra-550b-a55b:free` | 3B–55B active | **Free** | **Free** | Subject to OpenRouter `:free` rate caps and provider logging; non-sensitive dev/testing only |
| `nvidia/nemotron-3-super-120b-a12b` | 12B / 120B MoE | ~$0.075–0.08 | ~$0.40 | Cheap-tier price (~$1.73 per 12M-token project); also hostable locally on A100 80 GB / PRO 6000 |
| `nvidia/nemotron-3.5-super-vl` | Multimodal | ~$0.06–0.15 | ~$0.35–0.47 | Vision-language variant on OpenRouter |
| `nvidia/nemotron-3-ultra-550b-a55b` | 55B / 550B MoE | ~$0.25–0.30 | ~$1.20–2.00 | Frontier reasoning MoE; too large for single-GPU campus hosting, use via API |

### 1.12 Side-by-side API keys comparison for agentic & LLM projects (checked 2026-12)

Use this table to compare API families for **agentic workflows, tool-calling, RAG, and student app keys** (separate from GPU and VPS hosting). 12M-token project cost assumes an 80% input / 20% output split with no caching.

| Family | Best-value model(s) | Input / Output ($/MTok) | ~12M project | Free tier? | Privacy / Nepal & agentic fit |
|---|---|---|---|---|---|
| **Gemini** | `gemini-2.5-flash-lite` · `3.1-flash-lite` · `3.8-flash` (`4-hydrogen` $1.50/$7.50) | $0.10/$0.40 · $0.25/$1.50 · $0.75/$3.75 *(doubles 2027-01-01)* | $1.92 – $16.20 | Yes (logged) | Nepal supported; great long-context & multimodal agents; paid tier not used for training |
| **Claude** | `Claude Haiku 5.5` · `Sonnet 5.5` · `Opus 5.5` | $0.10/$0.50 · $2.00/$10.00 · $4.00/$20.00 | $2.16 · $43.20 · $86.40 | No ($5 min) | Strong tool-use & coding agents; `Haiku 5.5` fits default $5 key, `Sonnet`/`Opus` demo-gated |
| **GPT (OpenAI)** | `gpt-5-nano` · `gpt-6-luna` · `gpt-4o-mini` · `gpt-6.2-sol` | $0.05/$0.40 · $0.10/$0.50 · $0.15/$0.60 · $2.00/$10.00 | $1.44 – $2.88 *(Sol $43.20)* | No | Nepal supported; strong structured JSON/function calling for agents |
| **Nemotron** | `Decision 8B:free` / `Nano:free` · `Nemotron 3 Super` · `Ultra` | $0 · ~$0.08/$0.40 · ~$0.25–0.30/$1.20–2.00 | $0 · ~$1.73 · ~$5.30–7.70 | Yes (`:free`, logged) | Built for agent routing/tool calls; **Nano & Super also hostable locally** on campus GPUs |
| **Llama** | `Llama 4 Scout` · `Llama 4 Maverick` · `Llama 3.3 70B` (OpenRouter) | $0.10/$0.30 · $0.35/$1.00 · ~$0.13–0.59/$0.40–0.79 | $1.68 · $5.76 · ~$2.20–7.50 | Via `:free` hosts | 1.31M context on `Scout`; host via OpenRouter (Groq/Together dropped serverless Llama) |
| **Qwen** | `qwen3.7-flash` · `qwen-flash` · `qwen3.8-flash` | $0.03/$0.13 · $0.05/$0.40 · $0.15/$0.47 | $0.60 – $2.57 | 1M/model (90d) | Ultra-cheap high-volume agent loops; route outside mainland PRC for sensitive data |
| **DeepSeek** | `deepseek-flash` (V4.1) · `deepseek-v4-pro` | $0.30/$1.20 peak ($0.15/$0.60 off-peak) · $1.32/$3.96 | $2.88 – $5.76 *(Flash)* | No | Strong reasoning at low off-peak price; **stored in PRC** on first-party API (use non-PRC OpenRouter host or non-sensitive data only) |
| **Kimi** | `Kimi K3.1 Pro` · `Kimi K3` *(K2 retiring Dec 2026)* | $2.00/$10.00 · $3.00/$15.00 *(0.1× cached)* | $43.20 – $64.80 | No | Frontier 1M reasoning/thinking; demo-gated ($25 cap) due to cost |

---

## 2. Aggregators and gateways

### 2.1 OpenRouter
Sources: https://openrouter.ai/pricing ; https://openrouter.ai/docs/api/reference/limits ; https://openrouter.ai/docs/guides/best-practices/spend-controls ; https://openrouter.ai/blog/tutorials/team-spend-controls-setup/ (checked 2026-12)

- **Pricing model:**
  - Inference is billed at each provider's list price with no per-request markup.
  - There is a fee on credit purchases: **5.5% on Standard, 8% on Business**.
  - BYOK (bring your own provider key) is free up to $25k/month of list-price usage, then 5%.
- **Free models** (`:free` IDs):
  - 20 RPM and **50 requests/day** if the account has bought less than $10 of credits.
  - **1,000 requests/day** once at least $10 has been purchased.
  - Failed attempts count against the daily cap, and a negative balance blocks free models.
- **Organizations:**
  - Standard includes 5 workspaces and budgets. Business adds 1,000 workspaces, EU/US in-region routing and a DPA on request. Enterprise adds SSO/SAML and invoicing.
  - Orgs default to 10 members, and support can raise this (per the tutorial).
  - Pooled **workspace** budgets are Enterprise-only. On other plans, use per-member **guardrails** plus per-key limits.
- **Per-key credit limits:**
  - Create keys with the **Management API** (`POST /api/v1/keys` with `name` and `limit`), adjust them with `PATCH /api/v1/keys/{hash}`, and disable keys the same way.
  - `limit_reset` supports periodic resets: daily, weekly or monthly at 00:00 UTC.
  - When a key's limit is exhausted, the API returns HTTP 402 with `limit_source: openrouter_key_limit`.
  - Guardrails can also restrict which models and providers a key may use (for example, block providers whose data policy you don't accept).

### 2.2 LiteLLM proxy (self-hosted, open source)
Source: https://docs.litellm.ai/docs/proxy/users (checked 2026-12)

- **Setup:** requires Postgres; budgets are not enforced without a database. Use Redis when running more than one instance.
- **Per-key budgets:** each virtual key can have `max_budget` (USD) plus an optional `budget_duration` (e.g. "30d") for automatic resets.
- **Team and user budgets:** a team gets a shared `max_budget`, `team_member_budget` sets a default per member, and users get personal budgets. `litellm_settings.max_budget` sets a global cap.
- **Rate limits:** `rpm_limit`, `tpm_limit` and `max_parallel_requests` per key, user or team. Per-model RPM/TPM limits per key are also available.
- **Model allow-lists:** the `models` field per key, or access groups.
- **Enterprise-only features:** per-model budgets on a key (`model_max_budget`) and per-model budgets per user.
- **Example:** `POST /key/generate {"team_id":"bit-2027","max_budget":5,"budget_duration":"180d","models":["student-cheap"],"rpm_limit":20}`
- **Fit:** LiteLLM can call Gemini, OpenAI, Anthropic, DeepSeek, Qwen and OpenRouter as upstreams, so it can sit in front of all of them and keep a single audit log.

### 2.3 Similar options (not deeply checked)
Portkey, Helicone, Cloudflare AI Gateway and Kong AI Gateway offer similar key and budget features. Details are **UNVERIFIED** in this pass.

### 2.4 How the college would issue per-student/project keys
**Option A (simplest, no server): OpenRouter org**
1. The college org account prepays credits, for example $500.
2. A small script, or a Google Form feeding Apps Script, calls the Management API to create one key per approved project:
   - name = project ID and student email
   - `limit` = $5 and `limit_reset` = null, so the cap is a one-time project budget
3. A guardrail restricts the key to an approved model list (cheap models plus free models). Students then add their own key to their app's `.env`.
4. Keys are revoked automatically at semester end with `PATCH disabled`.

**Option B (more control): LiteLLM on a small college VM**
1. LiteLLM runs on a small college VM or container with Postgres, behind HTTPS and Google SSO for the admin UI.
2. Upstream keys (Gemini, OpenAI, OpenRouter) are held only on the proxy.
3. Students receive virtual keys with a `max_budget` cap and team = cohort. The proxy logs every request for audit.
4. Students point their OpenAI-compatible SDK at `https://llm.<college-domain>/v1`.

---

## 3. Availability and payment from Nepal

| Provider | Nepal supported? | Source (checked 2026-12) |
|---|---|---|
| OpenAI API | **Yes.** "Nepal" is listed. | https://developers.openai.com/api/docs/supported-countries |
| Anthropic (Claude.ai and API) | **Yes.** Listed between Namibia and Netherlands. | https://www.anthropic.com/supported-countries |
| Gemini API / AI Studio | **Yes.** Listed between Nauru and Netherlands. | https://aistudio.google.com/docs/available-regions |
| DeepSeek, Qwen (Intl), Z.ai, MiniMax, Mistral, Groq, Together, Fireworks, OpenRouter | No published Nepal restriction was found. **UNVERIFIED** | — |

**Payment constraints. This is the real bottleneck, not country support.**
- Individual Nepali "dollar cards" (prepaid USD cards) have historically been capped at **USD 500/year** under NRB rules (2021 NRB rule, https://nepalitelecom.com/2021/03/nrb-international-payment-from-nepal-using-a-prepaid-card.html ; still cited in Jan 2026, https://ictframe.com/?p=106865).
- NRB Unified Circular 2082 reportedly allows **$3,000/year for the IT sector and $5,000 for IT exporters** (https://ictframe.com/?p=113199 ; https://www.b360nepal.com/detail/28246/can-federation-welcomes-nrb-directive-to-expand-foreign-currency-access-for-ict-sector). Whether a college counts as "IT sector" is **UNVERIFIED**. Confirm with the college's bank and NRB.
- Whether specific Nepali cards are accepted at OpenAI, Anthropic, Google or OpenRouter checkout: **UNVERIFIED**. Card acceptance depends on the issuing bank's enablement of card-not-present international transactions.
- **Implication:** a single institutional USD channel (one card or one wire) that funds **one** gateway account is much easier than funding five providers.
  - OpenRouter only: one $500 payment covers every model.
  - Gemini: Google Cloud billing could be funded with one prepayment.
  - Anthropic: invoicing is available for enterprise customers (https://platform.claude.com/docs/en/about-claude/pricing). Minimums for invoicing are **UNVERIFIED**.

---

## 4. Education programs

| Program | Benefit | Eligibility | Nepal? | How to apply | Source (checked 2026-12) |
|---|---|---|---|---|---|
| **Google Workspace for Education (Fundamentals, free)** | Includes "Gemini for Education" (the Gemini app), "Gemini Notebook" (the NotebookLM successor naming on the page), Gemini in Classroom and Workspace Studio. Gemini in Docs/Sheets/Slides is "Limited Access". Data "not reviewed by anyone or used to train AI models". | Institutions on Workspace for Education | Yes, if the college is on an Education edition (not a regular Business edition, **UNVERIFIED** which one it uses) | Admin console: turn on the Gemini service | https://edu.google.com/workspace-for-education/editions/compare-editions/ |
| **Education Plus / Google AI Pro for Education add-on** | Full Gemini in Docs/Sheets/Slides. The add-on also adds Gmail, Meet and Chat plus premium models. | Paid | Yes | Google reseller | same |
| Gemini student offer (consumer) | Free year of Google AI Plus in 140+ markets, or AI Pro in the US. Sign up by 2026-12-31. | University students, 18+ | Nepal **UNVERIFIED** | gemini.google.com/students | https://macrumors.com/2026/08/19/students-free-year-google-ai-pro ; https://support.google.com/gemini/answer/16417758 |
| **Google Cloud education credits** | Up to $100 per teaching staff member and $50 per student, per course | Degree-granting non-profit institutions (outside the US) | Likely, **UNVERIFIED** | The faculty member applies per course | https://cloud.google.com/edu/faculty |
| Gemini API via those credits | Whether Cloud edu credits cover Gemini API (Vertex AI) usage | — | **UNVERIFIED**. Ask CloudEduGrants@google.com | — | https://support.google.com/google-cloud-higher-ed/answer/11448439 |
| **ChatGPT Edu** | GPT-6, no training on data, SSO/SCIM, admin console. Price not published. No API credits mentioned. | Universities | Not stated | Contact sales | https://chatgpt.com/business/education |
| OpenAI Researcher Access Program | Up to $1,000 in API credits, 12 months. Another 2026 version of the page shows $200 per user per month (**conflicting, UNVERIFIED**). | Researchers in API-supported countries (Nepal is supported) | Yes | https://openai.com/form/researcher-access-program | https://help.openai.com/en/articles/10139500-researcher-access-program-faq ; https://openai.com/science/researcher-access/ |
| OpenAI Codex student credits | $100 in ChatGPT/Codex credits, **not API** | Students in the US and Canada only | No | — | https://help-lb.openai.com/en/articles/20001147-codex-credits-for-students-terms-of-service |
| **Claude for Education** | University-wide plan, Learning mode, admin controls. No API credits mentioned. A separate free Claude program covers academic scientists. | Institutions | Yes (Anthropic supports Nepal) | Contact Education sales; scientists: claude.com/programs/team-plan-for-scientists | https://claude.com/solutions/education |
| Claude Campus (Builder Club and others) | $3,600 stipend. Undergraduate club leaders get API credits to share with members. | Students worldwide, 18+, with work authorization | Yes ("anywhere in the world") | Applications open around Sept 1–12. **Closed for 2026–27**; reapply in Sept 2027. | https://claude.com/programs/campus |
| **GitHub Student Developer Pack** | Copilot for students (unlimited completions plus an AI credit allowance), Azure $100, Heroku $13/month for 24 months, Appwrite, Deepnote. No LLM API credits. | Verified students | Yes (global) | education.github.com with a school email or ID | https://education.github.com/pack |
| **Azure for Students** | $100 credit for 12 months, renewable while a student, no card required. Azure OpenAI and Foundry models are usable with the credit. | Full-time university students, school email | Country list **UNVERIFIED** | azure.microsoft.com/free/students | https://azure.microsoft.com/en-us/free/students |
| **Hugging Face** | PRO $9/month with $2/month of inference credits. Team $20/user/month. **Academia Hub** about $10/seat/month (annual contract, $2/seat/month inference credits; a reported 250-seat minimum is **UNVERIFIED**). | Individuals / university procurement | Yes | huggingface.co/pricing; sales | https://huggingface.co/pricing ; https://huggingface.co/docs/hub/academia-hub |

The most useful items:
1. The free Gemini app and Notebook through Workspace for Education.
2. Azure for Students: $100 per student with no card required. This sidesteps the NRB card limits for individual students.
3. GitHub Student Pack for Copilot.
4. The OpenAI Researcher Access Program for MSAI faculty research.

---

## 5. Cost model

**Assumptions**
- A typical project uses 5M (light), 12M (typical) or 20M (heavy) tokens across development, testing and demo.
- The split is **80% input / 20% output**, which is typical for chat or RAG apps that resend context.
- Blended price per MTok = 0.8 × input price + 0.2 × output price.
- No caching or batch discounts are applied, so these are upper-bound estimates.

<!-- dashboard:api-cost -->
| Tier | Model (price in / out) | Blended $/MTok | 5M | 12M | 20M | 100 projects @ 5M / 12M / 20M |
|---|---|---|---|---|---|---|
| Cheap | Claude Haiku 5.5 or GPT-6 Luna ($0.10 / $0.50) | 0.8×0.10 + 0.2×0.50 = **$0.18** | $0.90 | $2.16 | $3.60 | $90 / $216 / $360 |
| Balanced | Gemini 3.1 Flash-Lite ($0.25 / $1.50) | 0.8×0.25 + 0.2×1.50 = **$0.50** | $2.50 | $6.00 | $10.00 | $250 / $600 / $1,000 |
| Strong | Claude Sonnet 5.5 or GPT-6.2 Sol ($2.00 / $10.00) | 0.8×2 + 0.2×10 = **$3.60** | $18.00 | $43.20 | $72.00 | $1,800 / $4,320 / $7,200 |

**Sensitivity**
| Model | Blended $/MTok | Per project at 12M |
|---|---|---|
| DeepSeek V4.1 Flash, peak ($0.30 / $1.20) | $0.48 | $5.76 |
| DeepSeek V4.1 Flash, off-peak | $0.24 | $2.88 |
| Gemini 3.8 Flash, 2026 price ($0.75 / $3.75) | $1.35 | $16.20 |
| Gemini 3.8 Flash, **2027 price** ($1.50 / $7.50) | $2.70 | $32.40 |

Free models (Gemini free tier, GLM-4.7-Flash, OpenRouter `:free`) can absorb much of the development traffic, so real spend should sit below the table.

**Recommended per-project caps**
- **Default: $5 per project** on cheap or balanced models. This covers a 20M-token project on the cheap tier ($3.60) and about 10M tokens on the balanced tier.
- **Top-up: +$10** on faculty approval, for heavy RAG or agent projects or an MSAI capstone.
- **Strong models: $25 hard cap per project**, by request only, for the final demo or evaluation. Develop on cheap models and switch only for the demo.
- **Annual pool budget:**
  - 100 × $5 = $500 baseline
  - about 30 top-ups × $10 = $300
  - about 10 strong-model approvals × $25 = $250
  - **≈ $1,050 per year**, or **≈ $1,200 with the OpenRouter fee and buffer**

---

## 6. Recommended setup and governance

### Recommended pool (cheapest reliable)
1. **Gateway: OpenRouter organization account (Standard plan) as the single billing point.**
   - One USD payment from Nepal (5.5% fee) gives access to every model above.
   - Per-key `limit` and guardrails provide per-project caps.
   - The $10+ purchase unlocks 1,000 free-model requests/day for the org.
   - Issue keys from a Google Form + Apps Script workflow, using college Google accounts for identity.
2. **Default model allow-list (one OpenRouter key per project):**
   - **Default $5/project pool (cheap & reliable):** `Nemotron 3 Super` (~$0.08/$0.40), `Qwen3.7/3.8 Flash` (~$0.03–0.15/$0.13–0.47, via non-PRC hosts where available), `Claude Haiku 5.5` ($0.10/$0.50), `GPT-5-nano` / `GPT-6-luna` ($0.05–0.10/$0.40–0.50), and `Gemini 3.1 Flash-Lite` ($0.25/$1.50).
   - **Free development endpoints:** OpenRouter `:free` models (including `Nemotron 3 Nano Omni:free`, `Nemotron 3.5 Decision 8B:free`, `Nemotron 3 Ultra:free`) for prototyping with synthetic/non-sensitive data.
   - **Demo / research-gated models ($25 hard cap, explicit approval):** `Kimi K3` ($3.00/$15.00; `Kimi K3.1 Pro` $2.00/$10.00 — 20–30× costlier than default pool), `Claude Sonnet 5.5` ($2.00/$10.00), and `GPT-6.2 Sol` ($2.00/$10.00).
   - **On-campus privacy-safe endpoint:** Locally hosted `Nemotron 3 Nano (30B-A3B)` / `8B` (and `Nemotron 3 Super` in Phase 2/3) on the GPU access portal for student records, college automation, and zero-marginal-cost traffic.
3. **Students' own free layer:**
   - Students use Gemini API free-tier keys for prototyping with non-personal data (Nepal is supported, no card needed).
   - Students use Azure for Students' $100 credit.
4. **Phase 2 (optional, once the center has a sysadmin): LiteLLM proxy** on a college server, in front of OpenRouter, a direct Gemini paid key and optionally direct Anthropic and OpenAI.
   - Gains: one OpenAI-compatible endpoint, central logs, per-cohort teams, and removal of the 5.5% fee on directly billed providers.
   - Cost: hosting and maintenance.

### Governance notes
- **Key security:**
  - Never ship pool keys in frontend or JavaScript code. Students must call the LLM from a server or serverless function.
  - Keys go in `.env` files and are git-ignored. Enable GitHub secret scanning.
  - Use one key per project, revoke keys at semester end, and use daily or weekly `limit_reset` to stop runaway loops.
  - The provisioning (Management) key stays with center staff only.
- **Data privacy:**
  - Paid Gemini, OpenAI and Anthropic API traffic is not used for training by default.
  - The Gemini **free tier is used to improve products** (https://aistudio.google.com/docs/pricing), so ban personal or college data there.
  - Add an acceptable-use policy: no student records, health data or third-party personal data in prompts. Use synthetic data for demos.
- **Chinese providers (DeepSeek, Qwen, GLM, MiniMax, Kimi):**
  - The DeepSeek privacy policy states data is "collect[ed], process[ed] and store[d] … in People's Republic of China" (https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html, checked 2026-12). PRC laws can compel access.
  - Allow these providers only for non-sensitive projects. Where possible, use them via non-PRC hosts (Together, Fireworks or OpenRouter routed to US/EU providers), since those run the open weights outside China.
  - Alibaba International (Singapore region) is outside mainland China. Its residency terms are **UNVERIFIED**.
- **Monitoring:**
  - Send a weekly spend report from the OpenRouter activity export or the LiteLLM UI.
  - Alert at 80% of the pool.
  - Keep a reserve: do not fund more than about 3 months ahead, because prices change. Gemini 3.8 Flash doubles on 2027-01-01.
