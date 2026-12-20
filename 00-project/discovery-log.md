# Discovery Log

Findings from Phase 1 discovery. Rounds 01–04 were conducted in a ChatGPT session before this repository existed and are recorded here as reported by the user. All entries are user observations or estimates, not results of a formal institutional audit.

## Round 01 — Institutional mandate

- The initiative is **faculty-proposed**; it has not yet been formally approved by leadership. [ESTIMATE: user]
- The sponsor or lead is **not yet decided**. [ESTIMATE: user]
- The main reason leadership would support it: **comprehensive institutional AI transformation**. [ESTIMATE: user]
- Candidate partners already in view: Madan Bhandari University (resource sharing) and IIT Madras (student exposure). [ESTIMATE: user]

## Round 02 — Academic profile

- Programs: BIT, BSCS, BBA, MBA, MSAI, MSIE. [ESTIMATE: user]
- Two broad divisions: **Technology** and **Business**. [ESTIMATE: user]
- Program-to-division mapping: Technology = BIT, BSCS, MSAI; Business = BBA, MBA. MSIE's placement is unconfirmed. [ASSUMPTION]
- About **1,500 students**, mostly undergraduate. [ESTIMATE: user] *Superseded by Round 09: 1,000+ students.*
- About **50–80 faculty members**. [ESTIMATE: user]
- The Center should serve both divisions. [ESTIMATE: user]

## Round 03 — Current AI adoption

- Student AI use is **widespread**. [ESTIMATE: user]
- Commonly used tools: ChatGPT, Google Gemini, Claude. [ESTIMATE: user]
- Faculty readiness is **mixed**: some are proficient, many need practical training. [ESTIMATE: user]
- There is **no clear institutional AI policy** that the user is aware of. [ESTIMATE: user]
- Computing infrastructure is **basic** (standard computer labs; no GPU servers identified). [ESTIMATE: user]
- The user's concern: students complete assignments with ChatGPT and similar tools without real understanding, and still receive grades. [ESTIMATE: user]

## Round 04 — Assessment practices

- Methods in use: individual assignments, group and individual projects, presentations, practical labs. [ESTIMATE: user]
- Viva or defense of submissions happens **sometimes**, depending on the faculty member. [ESTIMATE: user]
- There is **no standard AI-use disclosure** requirement. [ESTIMATE: user]
- Grading uses mixed approaches (rubrics, examinations, faculty judgment). [ESTIMATE: user]
- **Systematic redesign of assessments for AI has not been adopted.** [ESTIMATE: user]

## Round 05 — Faculty development and IT capability (complete)

### Findings

- King's runs general faculty development programs and workshops **about once every three months**. [ESTIMATE: user]
- AI training does **not** have to follow that cycle. The Center can set its own timing and frequency. [ESTIMATE: user]
  - *Implication:* The training design in `03-faculty-readiness` is free to choose its own cadence (for example, short frequent sessions plus clinics), and can still use the quarterly FDPs for institution-wide sessions.
- The LMS is **Moodle**. [ESTIMATE: user]
- Staff and students use **Google Workspace**. [ESTIMATE: user]
- Academic records (grades, attendance) are **partly in Excel sheets held in various places and partly in Moodle**; there is no single central record. [ESTIMATE: user]
  - *Implications:*
    - Moodle is the natural point of integration for AI tutors, disclosure forms and learning analytics. Its version and hosting (self-hosted or vendor) are still to confirm.
    - Google Workspace gives access to Gemini for Education and NotebookLM. Which features King's license includes needs checking in `07-ai-resources`.
    - Scattered Excel records are a data-quality and privacy risk, and the main obstacle to analytics and reporting automation. Records consolidation is likely a prerequisite for some `09-automation` workflows.

- **Moodle is run by Westcliff University**, not by King's. [ESTIMATE: user]
  - *Implication:* King's cannot install Moodle plugins on its own. Any AI integration inside Moodle needs Westcliff approval. In the near term, AI tools should run alongside Moodle (Google Workspace, external web apps, links from course pages) rather than inside it.
- King's has **very limited in-house IT staff** and **no in-house software development**. [ESTIMATE: user]
- Proposed capacity model: the initiative lead (background in AI and IT) provides technical direction, supported by **student interns** and **a small number of new hires** to run an in-house setup. [ESTIMATE: user]
  - *Implications:*
    - The Center can grow its own technical team, which also gives students real project experience.
    - Key-person risk: early technical capability depends heavily on one person, so documentation, handover and continuity of interns must be designed in.
    - Automations and agents should favor low-maintenance, well-documented tools that interns can support (`09-automation`).
    - Staffing (interns, hires, supervision time) must be costed in `10-roadmap`.

- **Management is open to experimentation**, including pilots. [ESTIMATE: user]
- Faculty **can change assessment methods themselves for minor changes**. Major changes need Westcliff approval, but the process is flexible. [ESTIMATE: user]
  - *Implication:* Assessment redesign can start as faculty-level pilots (disclosure statements, viva, process evidence) inside existing course structures. Changes that alter course weightings or learning outcomes are grouped into a single, planned Westcliff submission.
- The Center will design programs **for both the Technology and Business divisions together**, as one institution-wide initiative. [ESTIMATE: user]
- **King's manages its own website and servers.** [ESTIMATE: user]
  - *Implication:* King's can host its own AI applications (chatbots, internal tools, GPU services) on its own infrastructure, independent of Westcliff's Moodle.

## Round 06 — Research activity and computing workloads (complete)

### Findings

- ML coursework runs mainly on **Google Colab and Kaggle** (free cloud notebooks); some students use **their own laptops**. [ESTIMATE: user]
  - *Implications:*
    - Current coursework is already served at near-zero cost. A GPU lab is not needed for introductory ML; its case rests on heavier workloads such as deep learning, fine-tuning, MSAI theses and research.
    - Free-tier limits (session timeouts, GPU quotas, availability) are the likely pain point to quantify in `06-infrastructure` and `07-ai-resources`.
    - Reliance on own laptops creates unequal access between students with and without capable hardware.

- Final-year projects and theses are **mostly web apps that call AI APIs**, with **some deep learning projects**. [ESTIMATE: user]
- The intent is to move toward **LLM-based projects and heavier compute**, so students are not limited by current resources. [ESTIMATE: user]
  - *Implications:*
    - Demand comes in three workload tiers, each with a different cheapest solution:
      - API-based apps: API credits and keys, with no GPU needed.
      - Deep learning: GPU hours, either from free tiers or rented cloud.
      - LLM fine-tuning and local inference: dedicated GPU memory (VRAM). This is the strongest case for on-premise or reserved GPUs.
    - A shared, managed pool of API credits may matter more to most students than GPUs. Currently each student likely pays for, or improvises, their own API access. This needs confirming.
    - The infrastructure plan should be sized to the planned LLM and heavier workloads, not only today's.

- Annual project volume: **about 100 API-based projects** and **about 30 deep learning projects**. The number of planned LLM-based projects is not yet estimated. [ESTIMATE: user]
- **Students pay for API access themselves**; the college does not provide keys or credits. [ESTIMATE: user]
  - *Implications:*
    - This is an equity and quality issue. Students who cannot pay may limit their project scope, or share keys insecurely.
    - It is also a quick, low-cost win: a college-managed API credit pool for about 100 projects, using low-cost models and per-project spending caps, could be the Center's first visible service. Cost per project still needs to be calculated in `07-ai-resources`.
    - About 30 deep learning projects a year gives a first sizing input for GPU hours in `06-infrastructure`.

- **No specific faculty research workloads exist yet.** Research capacity is a goal: as a college teaching Master's and undergraduate students and moving toward an AI initiative, King's needs resources to build strong AI foundations and research. [ESTIMATE: user]
- The number of LLM-based projects is **not yet known**. [ESTIMATE: user]
- Direction: **plan a minimal baseline first, then scale up** with demand (recorded as D-006).
  - *Implication:* `06-infrastructure` should define a minimal starting tier sized for the known volume (about 100 API projects and about 30 deep learning projects), with LLM work and research as defined scale-up triggers rather than up-front purchases.

## Round 07 — Financial feasibility (complete)

### Findings

- No fixed budget exists. The preferred starting level is **Tier 2 (modest investment)**: everything in Tier 1 (free programs, a shared API credit pool, in-house training) plus interns, paid cloud GPU time and one GPU workstation. Expansion follows demonstrated use cases (recorded as D-007). [ESTIMATE: user]
- The Center will **actively apply for free academic programs and pursue partnerships and outreach** to stretch the budget. [ESTIMATE: user]
  - *Implications:*
    - `10-roadmap` prices Tier 2 in detail in NPR, and defines Tier 3 as a costed expansion with explicit triggers (for example, sustained GPU queue time, LLM project count, research grants).
    - `07-ai-resources` and `08-partnerships` become a running pipeline of applications (programs applied to, status, credits received), not a one-time list.
    - Including interns in Tier 2 means intern stipends are a recurring cost line.

- King's **has existing industry contacts, vendors, sponsors and alumni** who could support the Center. They are not named here. The initiative lead will reach out based on candidate categories proposed in `08-partnerships`. [ESTIMATE: user]
3. Are there existing vendors, sponsors or alumni who could support the Center?

## Round 08 — Sizing for the presentation (2026-12-14)

- Size the college-wide local AI model for **60–70 students using it at the same time**, not the whole student body. [ESTIMATE: user]
- **Correction (2026-12-14):** King's already has **one NVIDIA RTX 4090 GPU (24 GB)** on campus. The earlier finding of "no GPU servers identified" (Round 03) is superseded. It is **dual-use**: it also serves video editing and other non-academic work, so it is not dedicated to teaching or research. [ESTIMATE: user]
- The college therefore still needs **dedicated academic GPU compute**, shared with students and faculty through a **GPU access portal** (recorded as D-010). [ESTIMATE: user]

## Round 09 — Actual student numbers (2026-12-17)

Supplied by the user as the actual student data. These replace the ~1,500 figure from Round 02.

| Group | Students |
|---|---|
| Total | 1,000+ |
| Technology programs | 500+ |
| MSAI | 20 |
| MBA — Data Analytics | 30 |
| MBA — Applied AI in Business | 30 |

- Not stated: whether the 20 MSAI students are counted inside the 500+ Technology figure, and the split between BSIT and BSCS.
- *Implication:* the three AI-focused Master's groups total **80 students**. They are the most predictable users of the API pool and, for MSAI, of GPU time.

## Round 10 — Faculty training series, session 1 (2026-12-20)

- Faculty AI training will run as a **series**. Session 1 is a **2-hour** hands-on session on **Monday 2026-12-21**, on automating faculty workflows with **Google Workspace Studio**. [ESTIMATE: user]
- Faculty use **@westcliff.edu** accounts on a Google Workspace **Education** plan (2 TB storage), and **Workspace Studio is available** on those accounts. [ESTIMATE: user]
- About **35–40 faculty** will attend, with their own laptops; campus Wi-Fi is reliable. [ESTIMATE: user]
- Scope agreed: session 1 builds **one flow** per person. The closing demo shows the **whole series** (design, develop, execute, evaluate, track, analytics, reporting) and other assistants (ChatGPT Projects, Claude). The presenter has a **paid Claude** account. [ESTIMATE: user]
  - *Implications:*
    - The @westcliff.edu domain is administered by Westcliff, not King's. Workspace settings, data rules and any flow shared outside the domain fall under Westcliff's administration.
    - Faculty training is a series rather than one workshop every 3 months (Round 05). Session spacing is open; see `03-faculty-readiness/session-01-workspace-studio.md` §7.
- **Update (2026-12-20, later):** the session 1 use cases changed to two academic flows the user expects faculty to relate to: (A) a **project feedback assistant** that assesses each student's project slides from a Google Form submission against the project rubric, with a summary and criterion-level feedback for the teacher to review; and (B) **teaching materials from a syllabus or textbook chapter** dropped into a Drive folder (quiz, discussion tasks), with **NotebookLM** used for learning maps, infographics and slides. College administration workflows are out of scope for the session. Claude is shown by the presenter only, since faculty all have Google Education accounts but not Claude. The series is not mentioned in the session slides or handout. [ESTIMATE: user]
