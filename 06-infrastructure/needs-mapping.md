# Computing Needs Mapping — by Level and Division

*Status: draft for review. 2026-12-10.*

This note maps what each student group needs against what King's has now, and the gap. How each need is met, and what it costs, is decided in [compute-recommendation.md](compute-recommendation.md) (D-009). This note does not repeat prices.

**Groups**

- **Bachelor's, Technology:** BIT, BSCS
- **Bachelor's, Business:** BBA
- **Master's, Technology:** MSAI
- **Master's, Business:** MBA (MSIE placement unconfirmed, A-002)

Source of current-state facts: discovery Rounds 03–06 [ESTIMATE: user]. Needs and gaps are proposals [ASSUMPTION] until checked against course syllabi in Phase 3.

## 1. Summary table

| | Bachelor's — Technology | Bachelor's — Business | Master's — Technology (MSAI) | Master's — Business |
|---|---|---|---|---|
| **Learning needs** | Python, data science, ML and deep learning fundamentals; building apps with LLM APIs; RAG and agents basics; responsible AI | AI literacy; using AI for analysis, writing and research with verification; business analytics; no-code automation; ethics and integrity | Deep learning, LLM fine-tuning, evaluation, deployment; research methods; reproducible experiments | AI strategy and decision-making; AI in operations, marketing and finance; governance and risk; AI-assisted analytics |
| **Computing** | Free notebooks for coursework; GPU hours for about 30 deep learning projects a year; API credits for about 100 app projects a year (shared with other groups) | Standard lab PCs and laptops; general AI assistants. **No GPU needed** | Larger GPU memory for fine-tuning (7B–14B) and local model hosting; reserved GPU time at thesis peaks | Standard PCs; general AI assistants; occasional API credits for capstone prototypes |
| **Software** | Python, Jupyter, PyTorch, scikit-learn, Hugging Face libraries, Git/GitHub, Docker; Ollama or vLLM; a vector database | Google Workspace with Gemini and NotebookLM (if included, A-007); spreadsheets; a BI tool (Looker Studio is free); no-code automation (e.g., n8n) | Everything in Bachelor's Technology, plus experiment tracking, fine-tuning libraries (e.g., Unsloth/PEFT), and a job scheduler on the shared workstation | Same as Bachelor's Business, plus analytics and data-visualization tools for case work |
| **Faculty and staff** | Faculty able to supervise API, ML and deep learning projects; a lab administrator (intern) for accounts and quotas | Faculty trained in AI literacy and AI-aware assessment | Faculty with research-level ML and LLM experience; technical support for the GPU workstation | Faculty able to teach AI strategy and governance with business cases |
| **Available now** | Colab, Kaggle, own laptops; students pay for their own APIs; one RTX 4090 on campus, shared with video editing | Lab PCs; widespread personal use of ChatGPT, Gemini, Claude; no structured AI teaching found | Colab, Kaggle, own laptops; no on-campus GPU; no research compute | Same as Bachelor's Business |
| **Gap** | Paid API access is unequal; no supervised GPU access beyond free quotas; no shared model server | No structured AI literacy or verification teaching; tool access depends on personal accounts; no clear use rules | No GPU with enough memory for fine-tuning or local LLMs; no reserved compute for theses; no research workflow | No structured AI-for-business curriculum element; no shared AI tools beyond personal accounts |

## 2. How the approved compute model (D-009) closes each gap

| Gap | Closed by | Owner module |
|---|---|---|
| Unequal API access (Technology projects; Business capstones) | Shared API credit pool with per-project capped keys | 07-ai-resources |
| GPU beyond free quotas | Prepaid cloud GPU account; entry workstation (Build A) | 06-infrastructure |
| Local model hosting and privacy-sensitive work | Build A running 7–14B models; upgrade to Build B on triggers | 06-infrastructure |
| MSAI fine-tuning and thesis peaks | Cloud A100 hours, plus academic credit applications; Build B when demand proven | 06, 07 |
| Business students' tool access | Workspace Gemini and NotebookLM, if included in the license (to verify, A-007); free academic programs | 07-ai-resources |
| Literacy, verification and use rules | Not a compute problem: covered by AI literacy pathways, policy and assessment | 02, 04, 05 |
| Faculty and staff capability | Faculty training; interns as lab administrators | 03, 10 |

## 3. Observations

- **Business students' needs are mostly about skills, rules and tool access, not computing.** Most of the work for the Business division sits in modules 02, 03, 04 and 05, not in infrastructure.
- **Master's Technology (MSAI) is the main driver for heavier hardware.** Thesis workloads are the clearest trigger for upgrading to Build B.
- **One shared model server serves everyone.** Once Build A runs a local model, Business and Technology students can both use it through a simple web interface, at no per-token cost.
- **Staffing is part of the computing need.** Without a lab administrator (intern) and documented procedures, the workstation and the API pool cannot be run safely.
