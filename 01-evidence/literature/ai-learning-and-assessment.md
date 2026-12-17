> **Literature synthesis, compiled 2026-12-11** by AI-assisted research. Every cited source was opened; the reference list marks each as full text, abstract only or landing page. Sources that could not be opened are listed as gaps and are not used as evidence. Key sources are registered as R-010 to R-015 in `../research-register.md`.

# Literature review: AI dependence, AI detection, assessment redesign and AI literacy
## Evidence base for King's College (Kathmandu) AI-in-assessment planning

Prepared: 2026-12-11. Scope: 2019–2026 sources, focus on 2023–2026.

**Verification rule used.** Every source below was located and opened during this review. Each reference entry says how much of it was read:
- **full text**: the full article or page was read.
- **abstract only**: only the abstract and metadata were read (publisher page, arXiv, Crossref, Semantic Scholar or Europe PMC).
- **landing page / secondary**: only an official landing page or a secondary description was read.

Several publisher and agency sites (ACM, Elsevier, Nature, Taylor & Francis, Jisc, HEPI, TEQSA PDF, UCL) blocked automated access. Where that happened, the metadata and abstract came from Crossref, Semantic Scholar, Europe PMC or arXiv. **Sources located but not opened are not cited for any claim.** They are listed in Section 9.

---

## Key figures

Quantitative results cited in the sections below, collected for the dashboard.

<!-- dashboard:lit-figures -->
| Study | Measure | Group | Value | Unit |
|---|---|---|---|---|
| Bastani 2025 | Practice grades vs control | Unrestricted GPT ("GPT Base") | 48 | % change |
| Bastani 2025 | Practice grades vs control | Hint-giving tutor ("GPT Tutor") | 127 | % change |
| Bastani 2025 | Later exam without AI vs control | Unrestricted GPT ("GPT Base") | -17 | % change |
| Bastani 2025 | Later exam without AI vs control | Hint-giving tutor ("GPT Tutor") | 0 | % change |
| Liang 2023 | Detector false-positive rate | Non-native (TOEFL) essays | 61.3 | % |
| Liang 2023 | Detector false-positive rate | After vocabulary enrichment | 11.6 | % |
| Perkins 2024 | Detector accuracy | Unmodified AI text | 39.5 | % |
| Perkins 2024 | Detector accuracy | After adversarial edits | 17.4 | % |

"Hint-giving tutor, later exam" is reported as about the same as control; 0 is used as the plotted value.

---

## 1. AI dependence vs AI-assisted learning (RQ1)

### Key findings

1. **Unrestricted AI raised practice scores but lowered later unaided performance. Guarded tutoring removed that harm.** Bastani et al. ran a preregistered field RCT with about 1,000 Turkish high-school maths students (Fall 2023, four 90-minute sessions). GPT-4 access raised practice grades by 48% with "GPT Base" (a ChatGPT-like interface) and by 127% with "GPT Tutor" (prompts that give hints and do not hand over answers). On the later unassisted exam, GPT Base students scored 17% lower than controls who never had access (−0.054 on a 0–1 scale, p<0.05). GPT Tutor students scored about the same as controls (−0.004, not significant). Students used GPT Base as a "crutch" and asked for answers. The authors list these limitations: one school, one subject, short-term outcomes only, and an early-2023 model [Bastani 2025].
2. **A carefully designed AI tutor can outperform good teaching.** Kestin et al. ran an RCT in a Harvard physics course (N=194). Students using a custom AI tutor built on pedagogical best practice learned more, in less time, than students in an active-learning class. Median learning gains were more than double. The effect size was 0.63 by linear regression and 0.73–1.3 SD after correcting for a ceiling effect. Limitations: one elite institution, first exposure to the content, and Bloom levels up to "analyse" only [Kestin 2025]. **Read together with Bastani, the design of the AI use matters more than whether AI is present at all.**
3. **Substituting AI for the work harms understanding. Using it to complement the work helps.** Lehmann et al. ran two preregistered lab experiments and a field study. They found no overall effect of LLMs on learning. Students who used LLMs to *substitute* for learning activities (for example, generating solutions) covered more topics but understood each one less. Students who used them to *complement* learning (asking for explanations) understood more. LLMs widened the gap between students with low and high prior knowledge [Lehmann 2025, abstract only].
4. **Programming education.** Prather et al. studied 21 novice programmers using observation, interviews and eye tracking. Generative AI helped students who already had a plan. Struggling students had their metacognitive difficulties compounded, and many came away with an "illusion of competence": they thought they had done better than they had [Prather 2024, abstract only]. An earlier controlled study gave 69 learners aged 10–17 access to OpenAI Codex. Codex raised code-authoring scores (1.8x) and did not reduce performance on manual code-modification tasks. Retention one week later was slightly higher but not significantly so [Kazemitabaar 2023, abstract only]. In short, AI can help skill acquisition when students still have to write and modify code themselves.
5. **Better products, not better learning.** Fan et al. ran a randomised experiment with 117 university students on a writing task. The ChatGPT group improved essay scores the most, but knowledge gain and transfer did not differ from the other groups. The authors warn of "metacognitive laziness" [Fan 2025, abstract only]. This matches the King's faculty concern: a good AI-assisted submission does not show that the student has learned.
6. **Neural and ownership evidence (preliminary).** MIT Media Lab's "Your Brain on ChatGPT" (Kosmyna et al.) assigned 54 participants to LLM, search-engine or brain-only essay writing, and 18 completed a fourth, crossover session. The LLM group showed the weakest EEG connectivity, the lowest sense of ownership of their essays, and had trouble quoting their own essays. This is an **arXiv preprint, not peer reviewed**, with a small sample and a narrow task. Treat it as suggestive only [Kosmyna 2025, abstract only].
7. **Critical thinking (self-report and correlational studies).** Lee et al. (Microsoft Research and CMU, CHI 2025) surveyed 319 knowledge workers about 936 tasks. Higher confidence in GenAI was associated with *less* critical thinking, and higher self-confidence with *more*. Critical thinking shifted toward verifying, integrating and "stewarding" AI output [Lee 2025, abstract only]. Gerlich surveyed 666 UK participants. AI-tool use correlated r=+0.72 with cognitive offloading and r=−0.68 with critical thinking, and offloading mediated part of the effect. The data are cross-sectional and self-reported, and a correction was published in Sept 2025 [Gerlich 2025, full text]. Neither design supports causal claims.
8. **The meta-analytic picture is weaker than it is often presented.** The widely cited Wang & Fan (2025) meta-analysis reported g=0.867 for learning performance. It was **retracted in 2026** for "discrepancies in the meta-analysis" after more than 500 citations [Wang & Fan 2025 retraction; Bailey 2026]. Bartoš et al. showed that once publication bias is adjusted for, the evidence for benefit in that dataset disappears [Bartoš 2025, abstract only, preprint]. A broader preprint meta-analysis (133 studies, k=188) finds positive but uneven effects. Gains are strongest for measurable learning outcomes when LLMs act as tutors in sustained interventions, and fragile for learner autonomy [Huang 2025, abstract only, preprint].

**Bottom line for RQ1.** The strongest causal evidence (Bastani, Lehmann, Fan) points the same way. Unstructured, answer-giving AI improves the product but can harm independent performance and transfer. AI that is designed or required to scaffold, explain and make students attempt the work first can help, and sometimes strongly (Kestin). Effects depend on prior knowledge and tend to widen gaps. Much of the optimistic evidence is low quality or biased.

---

## 2. AI-detection software (RQ2)

### Key findings

1. **Bias against non-native English writers.** Liang et al. tested seven GPT detectors on 91 human-written TOEFL essays and 88 US eighth-grade essays. The average false-positive rate on the TOEFL essays was 61.3%. All seven detectors flagged 19.8% of them, and at least one detector flagged 97.8%. The US essays were classified accurately. Using ChatGPT to enrich the TOEFL essays' vocabulary cut false positives to 11.6%, which means the detectors can be gamed easily. The cause is low text "perplexity" (more predictable wording), which is typical of non-native writing. This is an opinion/perspective article in *Patterns* with a small sample [Liang 2023, full text]. **It is directly relevant to King's, where most students write in English as a second language.**
2. **Inaccurate and easy to evade.** Weber-Wulff et al. tested 14 tools, including Turnitin and PlagiarismCheck. They concluded the tools are "neither accurate nor reliable", lean toward labelling text as human-written, and perform much worse when text is obfuscated [Weber-Wulff 2023, abstract only]. Perkins et al. tested six detectors on 805 samples. Accuracy was 39.5% on unmodified AI text and 17.4% after simple adversarial techniques. The authors advise against using detectors to establish integrity violations [Perkins 2024a, abstract only].
3. **Institutions are switching detection off.**
   - Vanderbilt disabled Turnitin's AI detector in Aug 2023. Even Turnitin's claimed 1% false-positive rate would have meant about 750 of its 75,000 annual papers wrongly flagged. Vanderbilt also cited lack of transparency, bias against non-native speakers and privacy [Vanderbilt 2023].
   - Waterloo stopped using it in Sept 2025. Its internal testing flagged human-written text as 100% AI, it cited bias against non-native English writers, and it judged the cost (paid in US dollars) to outweigh the benefit. Instructors were directed to course redesign support instead [Waterloo 2025].
   - The University of Cape Town ended AI scores from 1 Oct 2025 ("AI detectors are simply not reliable") and moved to process-focused assessment, oral exams and AI-use reflection [UCT 2025].
   - Curtin disabled the detector from 1 Jan 2026 and kept text-matching checks [Curtin 2025].
4. **A cautionary case.** The ABC (republished by RNZ) reported that Australian Catholic University logged nearly 6,000 alleged misconduct cases in 2024, about 90% of them AI-related. The university often relied on the Turnitin AI report alone, even though Turnitin says the report should not be the sole basis for action. Students had to prove their innocence over months. ACU dropped the tool in March 2025 [ABC/RNZ 2025].
5. **Regulators are writing the same principle into policy.** Pakistan's HEC 2026 framework states: "Detection of AI use alone is insufficient to establish misconduct... Disclosure of AI use should not be an adverse factor in evaluation" [HEC Pakistan 2026, full text].

**Bottom line for RQ2.** Detectors have high and biased error rates for ESL writers, are easy to evade, and are being abandoned. This supports King's decision to rely on assessment redesign rather than detection.

---

## 3. Assessment redesign (RQ3)

### Key findings

1. **AI Assessment Scale (AIAS).** Perkins, Furze, Roe and MacVaugh proposed a five-level scale, from "No AI" to full AI use. Educators choose the permitted level according to the learning outcomes, which gives students clarity and gives institutions a policy tool that can be implemented quickly [Perkins 2024b, abstract only]. The revised AIAS (2025) keeps five levels, ending in "AI Exploration". It drops the traffic-light colours so the levels do not imply a ranking, and is "designed with assessment validity in mind" [Perkins 2025, abstract only].
2. **Warning: rules alone do not secure assessment.** Corbin, Dawson and Liu distinguish "discursive" changes, which are instructions students can ignore (traffic-light scales, permitted-use statements), from "structural" changes, which alter how the task itself works. Relying on discursive changes alone creates an "enforcement illusion" [Corbin 2025, abstract only]. **Implication:** an AIAS level or disclosure statement on an assignment that students take home does not verify learning by itself. It must be paired with secured checkpoints.
3. **Sydney two-lane model.**
   - Lane 1 (secured): supervised in-class tasks, viva voce or interactive orals, live simulations, and sparing use of exams, used to assure *all* learning outcomes.
   - Lane 2 (open): any unsupervised task is assumed to involve AI, and students are taught to use AI well.
   Most assessment should sit in lane 2, and the authors say there is "no viable middle ground" [Liu & Bridgeman 2023/2025, full text].
4. **TEQSA (Australia's higher-education regulator).** TEQSA's *Assessment reform for the age of artificial intelligence* (Nov 2023) came out of an expert forum led by Lodge, Howard, Bearman and Dawson. It proposes "two propositions and five principles" [UTS CIC 2023, landing page / secondary; the TEQSA PDF could not be opened, so its contents are not summarised here]. Pakistan's HEC framework sets a similar requirement nationally. Each institution must review all major assessments within 12 months so they are "resilient to AI use". It names five options: design for critical thinking and application; in-class supervised assessment for foundational skills; oral exams or presentations in key courses; authentic tasks that need local knowledge; and portfolios [HEC Pakistan 2026].
5. **QAA (UK).** QAA's July 2023 advice helps providers build programme-level assessment strategies. It sets out the strengths and weaknesses of different assessment formats and offers reflective questions [QAA 2023, news release only].
6. **Interactive orals: evidence and workload.**
   - Sotiriadou et al. (Griffith) found that scaffolded authentic tasks ending in an interactive oral helped prevent misconduct and built communication skills and professional identity. Students said tasks closer to real-world scenarios made them less likely to cheat [Sotiriadou 2020, abstract only].
   - Auckland Business School piloted 7-minute one-to-one conversations with 42 postgraduate students and scaled the format to 200+ undergraduates. Students attended in groups but were assessed individually, by several assessors working in parallel, within a normal exam timeframe. Marks were spread more evenly, students rated the process as fairer, and examiners needed training and careful scheduling [Richter & Dodd 2025].
   - Barba and Stegner (GWU) ran "conversational exams" in which 58 students coded live while explaining their reasoning, with supervised AI access. The exams took two days [Barba & Stegner 2026, abstract only].
   - **Workload evidence is still mostly practitioner reports, not controlled studies.** The common scaling levers are short orals (5–10 min), group sessions with individual marking, several assessors, and sampling orals rather than examining every student.
7. **Process-based and disclosure practices in use.**
   - UCT asks students to disclose and critically reflect on their AI use [UCT 2025].
   - IIT Delhi (2025) requires AI-assisted work to be declared in captions, footnotes or a statement. Its internal survey found at least 80% of students and 77% of faculty use AI tools [PTI/The Week 2025].
   - Shiv Nadar University uses a five-level AI policy, from prohibition to unrestricted use with all AI interactions documented, and an integrity board focused on education rather than penalties [Careers360 2026].
   - Per Corbin (2025), disclosure is useful for transparency and teaching but has to be combined with structural checks.

---

## 4. AI literacy frameworks (RQ4)

### Key findings

1. **Long & Magerko (CHI 2020)** synthesised interdisciplinary research into a set of core AI-literacy competencies, including the ability to "critically evaluate AI", plus design considerations for learner-centred AI [Long & Magerko 2020, abstract only]. It is the most-cited conceptual foundation for later frameworks.
2. **UNESCO AI Competency Framework for Students (2024)**, by Miao, Shiohira and Lao, sets out four competency dimensions: a human-centred mindset, ethics of AI, AI techniques and applications, and AI system design. It was launched in Sept 2024 [UNESCO 2024, landing page only]. It is written mainly for school-level curricula but can be adapted to foundation-year AI literacy.
3. **Digital Education Council AI Literacy Framework (March 2025)** is aimed at higher education. Its five dimensions are:
   - Understanding AI and data
   - Critical thinking and judgement (evaluating AI output, spotting bias)
   - Ethical and responsible use
   - Human-centricity, emotional intelligence and creativity
   - Domain expertise (evaluating AI within one's own discipline)
   [DEC 2025, landing page; Kelly 2025, full text]. It is the most directly relevant framework for BIT/BSCS/BBA/MBA.
4. **EC–OECD AI Literacy (AILit) Framework.** A draft was released in May 2025 and the final version launched on 18 June 2026. It has four domains (Engage with, Create with, Manage, and Design/Shape AI) and 19 competences across knowledge, skills and attitudes. It targets **primary and secondary** education [EC 2026; AILit 2026, landing pages].
5. **EDUCAUSE.** No EDUCAUSE AI-literacy source could be opened in this review, so none is cited.
6. **Teaching verification and hallucination awareness.** Direct intervention evidence in higher education is thin. Shoufan & Esmaeil asked 63 university students how they detect hallucinations. Students relied on intuition or on active verification (cross-checking, re-prompting), and many held misconceptions, such as seeing AI as a database that "invents" answers when it cannot find one. The authors recommend explicit verification protocols and accurate mental models of how generative AI works [Shoufan & Esmaeil 2026, abstract only, preprint]. Lee et al. (2025) show the professional skill is shifting toward verification and stewardship of AI output. A further lever comes from the tutoring evidence: Bastani's GPT Tutor shows that AI configured to make students attempt problems first can protect learning.

---

## 5. South Asia and developing-country evidence (RQ5)

### Key findings

1. **Nepal: no UGC Nepal AI guidance was found.**
   - An IIDS (Kathmandu) policy paper describes Nepali higher-education AI policy as "decentralized and often reactionary, lacking a unified national framework". Kathmandu University bans AI in exams but allows it in assignments with professor permission and disclosure. Tribhuvan University bans AI in exams and leaves coursework to individual professors. The paper urges UGC Nepal to drive AI readiness [Ren 2026, full text; this is an intern policy paper, not peer reviewed].
   - Nepal's National AI Policy 2025, approved by Cabinet, emphasises AI skills from school to university level. The Kathmandu Post coverage does not mention academic integrity or UGC [Prasain 2025].
2. **Nepal: small empirical studies.**
   - 64 Nepali undergraduates valued ChatGPT for ideas, rephrasing and grammar but worried about dependence and loss of creativity [Sherma 2024, abstract only].
   - 91 science undergraduates at Far Western University reported high adoption. Barriers were cost, connectivity, accuracy concerns and access mainly through mobile phones [Bhatta 2026, abstract only].
   - A literature synthesis recommends clear AI-use policies, AI-literacy programmes and integrity awareness in Nepali universities [Rawal 2025, abstract only].
   - No Nepali study yet measures learning outcomes or misconduct rates.
3. **Bangladesh.** Hasib & Islam interviewed 20 Khulna University students. Students used ChatGPT for assignments and research despite false references, and some had devised ways to bypass plagiarism detection. The authors call for clear guidelines and training in referencing and critical thinking [Hasib & Islam 2025, abstract only].
4. **Pakistan.**
   - Abbas, Jam & Khan surveyed 165 students, then ran a three-wave time-lagged study of 494. Higher academic workload and time pressure predicted more ChatGPT use, and ChatGPT use predicted procrastination, self-reported memory loss and lower academic performance. The abstract does not name the country [Abbas 2024, abstract only]. **Implication:** workload design is part of integrity design.
   - The HEC **Framework on Use of GenAI Tools in HEIs (2026)** is the most complete regulator-level model in the region. It requires AI-resilient assessment reviews within 12 months and disclosure. It states that detection alone is not evidence and that foundational courses need stricter controls than research contexts [HEC Pakistan 2026, full text].
5. **India.**
   - IIT Delhi's 2025 guidelines require declaration of AI use; its survey found at least 80% of students and 77% of faculty use AI [PTI/The Week 2025].
   - In the absence of a UGC India framework, NLSIU Bengaluru, a Delhi University college (Shaheed Bhagat Singh College of Business Studies) and AMU pair assignments with a viva or conversation. Shiv Nadar University uses a five-level policy with disclosure [Careers360 2026].

**Bottom line for RQ5.** South Asian institutions are converging on **exam bans, plus disclosure, plus viva/conversation, plus AI literacy**, and most still lack system-level guidance. Pakistan's HEC framework is the closest regional template and could inform Westcliff/UGC-aligned policy at King's.

---

## 6. International institutional practices (RQ6)

| Institution | Practice | Benefit | Lesson for King's |
|---|---|---|---|
| University of Sydney (Australia) [Liu & Bridgeman 2023/2025] | Two-lane assessment. Lane 1: secured in-class tasks, viva/interactive orals, supervised tests. Lane 2: open tasks where AI use is assumed and taught. | Simple and honest. Assures every learning outcome without banning AI. | Adopt as the King's master model. In each course, map every learning outcome to at least one Lane-1 checkpoint. All take-home work is Lane 2. |
| Auckland Business School (NZ) [Richter & Dodd 2025] | 7-minute interactive orals on coursework. Scaled to 200+ students with group sessions, individual marking and parallel assessors. | Fairer grade spread. Richer evidence of understanding. Students saw it as fair and job-relevant. | Short orals are feasible with 1,000+ students. Start with high-weight assignments, train examiners on rubrics, and use tutorial practice runs to reduce anxiety. |
| Griffith University (Australia) [Sotiriadou 2020] | Scaffolded authentic tasks ending in an interactive oral. | Reduced misconduct. Built communication skills and employability. | Pair authentic, Nepal-specific business/IT cases with a final oral. This suits BBA/MBA. |
| George Washington University (USA) [Barba & Stegner 2026] | "Conversational exam": live coding plus explanation, with supervised AI access. | 58 students examined in two days. Tests real skill even with AI present. | Template for BIT/BSCS/MSAI: short live code-and-explain sessions in labs. |
| University of Cape Town (South Africa) [UCT 2025] | Dropped AI detection (Oct 2025). Institution-wide AI in Education Framework, process-focused assessment, orals, AI-use reflection, staff short course. | Removes unfair accusations. Shifts effort into design and literacy. | A Global South peer that made the same switch. Copy the package: no detector, plus reflection statements, plus staff training. |
| University of Waterloo / Vanderbilt / Curtin [Waterloo 2025; Vanderbilt 2023; Curtin 2025] | Turned off Turnitin AI detection and redirected staff to assessment redesign support. Text-matching was kept (Curtin). | Avoids false positives and cost. Reallocates spending. | Do not buy AI detection. Keep only plagiarism text-matching and put the budget into faculty redesign time. |
| HEC Pakistan (national regulator) [HEC Pakistan 2026] | 12-month mandatory AI-resilience review of major assessments. Disclosure. Detection is not evidence. Stricter rules in foundational courses. | System-wide consistency, from a regional peer. | Use as a policy template. A 12-month review cycle with stricter Year-1 rules is directly transferable. |
| IIT Delhi and Shiv Nadar University (India) [PTI/The Week 2025; Careers360 2026] | Mandatory AI-use declaration (captions, footnotes, statement). Five-level use policy. Education-first integrity board. | Transparency and a low-cost start. Normalises honest use. | A low-cost first step for King's. Combine with Lane-1 checks, because disclosure alone is unenforceable (Corbin 2025). |

---

## 7. Implications for King's College

1. **Stop grading AI-produced products as evidence of learning.** Under Bastani, Fan and Lehmann, unaided performance and transfer are what count. Every course should include at least one **secured (Lane-1) checkpoint** per key learning outcome: an in-class task, a short viva, or live code-and-explain.
2. **Adopt a two-lane model with AIAS-style labels inside Lane 2.** Label each open task with a permitted AI level, and require a short **AI-use declaration and reflection**. Communicate clearly that labels and declarations are guidance, not security (Corbin 2025).
3. **Make vivas routine, short and scalable.** Use 5–10 minute orals on high-weight assignments, group sessions with individual marking, a common rubric, and examiner training. Start with random sampling plus all borderline or suspicious cases, then expand. Ensure fairness for students who speak English as a second language: assess understanding, not fluency.
4. **Do not procure AI detection.** The evidence shows high and biased false positives for non-native writers (Liang 2023), easy evasion, and institutional abandonment. If Westcliff systems include detection, adopt a rule like HEC's: a detector score is never evidence on its own.
5. **Shape how students use AI, not just whether they use it.** Promote "tutor-mode" use (hints, explanations, attempt first), for example with course-specific system prompts or a King's tutor bot. Kestin and Bastani show this protects or improves learning. Prioritise weaker and first-year students, since unstructured use widens gaps.
6. **Introduce a compulsory foundation AI-literacy module.** Base it on the DEC five dimensions, borrowing from UNESCO's 2024 framework. Include an explicit **verification and hallucination protocol** (cross-check sources, verify citations, re-prompt critically).
7. **Treat workload and time pressure as integrity levers.** Abbas et al. link them to heavier ChatGPT use. Spread deadlines and reduce low-value written busywork.
8. **Stricter rules for foundational courses, more open rules later** (HEC 2026). Year-1 programming and writing need more Lane-1 assessment. MSAI and MBA capstones can allow more AI, with process evidence.
9. **Fill the Nepal evidence gap.** No Nepali study measures learning or integrity outcomes and no UGC Nepal guidance exists. King's could run a baseline survey and pilot evaluation, for example comparing viva scores with written grades, and publish it. This would position the AI Center as a national reference point.
10. **Treat optimistic headline numbers with caution.** The most-cited positive meta-analysis has been retracted. Plan on the conservative evidence.

---

## 8. Reference list

### RQ1: Learning, cognition, dependence
- **[Bastani 2025]** Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*, 122. https://doi.org/10.1073/pnas.2422633122 (open copy: https://europepmc.org/article/PMC/PMC12232635). A correction was issued: https://doi.org/10.1073/pnas.2518204122. **Verified: full text** (Europe PMC).
- **[Kestin 2025]** Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports*, 15, 17458. https://doi.org/10.1038/s41598-025-97652-6. **Verified: full text** (Europe PMC PMC12179260).
- **[Lehmann 2025]** Lehmann, M., Cornelius, P. B., & Sting, F. J. (2024/2025). AI Meets the Classroom: When Do Large Language Models Harm Learning? arXiv:2409.09047 / SSRN. https://arxiv.org/abs/2409.09047 ; https://doi.org/10.2139/ssrn.4941259. **Verified: abstract only.**
- **[Prather 2024]** Prather, J., Reeves, B., Leinonen, J., MacNeil, S., Randrianasolo, A. S., Becker, B., Kimmel, B., Wright, J., & Briggs, B. (2024). The Widening Gap: The Benefits and Harms of Generative AI for Novice Programmers. *Proc. ICER 2024*, 469–486. https://doi.org/10.1145/3632620.3671116 ; https://arxiv.org/abs/2405.17739. **Verified: abstract only.**
- **[Kazemitabaar 2023]** Kazemitabaar, M., Chow, J., Ma, C. K. T., Ericson, B. J., Weintrop, D., & Grossman, T. (2023). Studying the effect of AI Code Generators on Supporting Novice Learners in Introductory Programming. *CHI '23*. https://arxiv.org/abs/2302.07427. **Verified: abstract only.**
- **[Fan 2025]** Fan, Y., Tang, L., Le, H., Shen, K., Tan, S., Zhao, Y., Shen, Y., Li, X., & Gašević, D. (2025). Beware of metacognitive laziness: Effects of generative artificial intelligence on learning motivation, processes, and performance. *British Journal of Educational Technology*, 56(2), 489–530. https://doi.org/10.1111/bjet.13544 ; https://arxiv.org/abs/2412.09315. **Verified: abstract only.**
- **[Kosmyna 2025]** Kosmyna, N., Hauptmann, E., Yuan, Y. T., Situ, J., Liao, X.-H., Beresnitzky, A. V., Braunstein, I., & Maes, P. (2025). Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task. arXiv:2506.08872 (preprint, not peer reviewed). https://arxiv.org/abs/2506.08872. **Verified: abstract only.**
- **[Lee 2025]** Lee, H.-P., Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R., & Wilson, N. (2025). The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers. *CHI '25*, Article 1121. https://doi.org/10.1145/3706598.3713778 ; https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/. **Verified: abstract only** (Microsoft Research page).
- **[Gerlich 2025]** Gerlich, M. (2025). AI Tools in Society: Impacts on Cognitive Offloading and the Future of Critical Thinking. *Societies*, 15(1), 6. https://doi.org/10.3390/soc15010006 (correction: https://doi.org/10.3390/soc15090252). **Verified: full text** (MDPI page, first ~100k characters).
- **[Wang & Fan 2025 retraction]** Wang, J., & Fan, W. (2025). RETRACTED: The effect of ChatGPT on students' learning performance, learning perception, and higher-order thinking: insights from a meta-analysis. *Humanities and Social Sciences Communications*, 12. https://doi.org/10.1057/s41599-025-04787-y. Retraction note (2026): https://doi.org/10.1057/s41599-026-07310-z. **Verified: metadata only** (Crossref record of the article and the retraction note; the notice text could not be opened).
- **[Bailey 2026]** Bailey, J. (2026, July 15). Study claiming AI helps students learn retracted. *Plagiarism Today*. https://www.plagiarismtoday.com/2026/07/15/study-claiming-ai-helps-students-learn-retracted/. **Verified: full text.**
- **[Bartoš 2025]** Bartoš, F., Martinková, P., & Wagenmakers, E.-J. (2025). Adjusting for Publication Bias Reveals No Evidence for the Effect of ChatGPT on Students' Learning Performance, Learning Perception, and Higher-Order Thinking. *PsyArXiv* (preprint). https://doi.org/10.31234/osf.io/8vs32_v1. **Verified: abstract only.**
- **[Huang 2025]** Huang, J., Wang, R. R., Liu, J.-H., Xia, B., Huang, Y., Sun, R., Xue, J. M., & Zou, J. (2025). A Meta-Analysis of LLM Effects on Students across Qualification, Socialisation, and Subjectification. arXiv:2509.22725 (preprint). https://arxiv.org/abs/2509.22725. **Verified: abstract only.**

### RQ2: Detection
- **[Liang 2023]** Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. https://doi.org/10.1016/j.patter.2023.100779 ; https://arxiv.org/abs/2304.02819. **Verified: full text** (Europe PMC PMC10382961).
- **[Weber-Wulff 2023]** Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., Waddington, L., et al. (2023). Testing of detection tools for AI-generated text. *International Journal for Educational Integrity*, 19, 26. https://doi.org/10.1007/s40979-023-00146-z ; https://arxiv.org/abs/2306.15666. **Verified: abstract only.**
- **[Perkins 2024a]** Perkins, M., Roe, J., Vu, B. H., Postma, D., Hickerson, D., McGaughran, J., & Khuat, H. Q. (2024). GenAI Detection Tools, Adversarial Techniques and Implications for Inclusivity in Higher Education. *International Journal of Educational Technology in Higher Education*, 21, 53. https://arxiv.org/abs/2403.19148. **Verified: abstract only.**
- **[Vanderbilt 2023]** Vanderbilt University Brightspace team. (2023, Aug 16). Guidance on AI Detection and Why We're Disabling Turnitin's AI Detector. https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/. **Verified: full text.**
- **[Waterloo 2025]** University of Waterloo, Associate Vice-President Academic. (2025). Discontinuing use of AI detection functionality in Turnitin – September 2025. https://uwaterloo.ca/associate-vice-president-academic/discontinuing-use-ai-detection-functionality-turnitin. **Verified: full text.**
- **[UCT 2025]** Mashinini, G. (2025, July 24). UCT scraps flawed AI detectors. *UCT News*. https://news.uct.ac.za/article/-2025-07-24-uct-scraps-flawed-ai-detectors. **Verified: full text.**
- **[Curtin 2025]** Curtin University. (2025, Sept 4). Update on Turnitin AI detection tool. https://www.curtin.edu.au/news/oasis-news/update-on-turnitin-ai-detection-tool/. **Verified: full text.**
- **[ABC/RNZ 2025]** Bergin, J. (ABC News), republished by RNZ. (2025, Oct 9). University wrongly accuses students of using artificial intelligence to cheat. https://www.rnz.co.nz/news/world/575416/university-wrongly-accuses-students-of-using-artificial-intelligence-to-cheat. **Verified: full text** (news report).

### RQ3: Assessment redesign
- **[Perkins 2024b]** Perkins, M., Furze, L., Roe, J., & MacVaugh, J. (2024). The Artificial Intelligence Assessment Scale (AIAS): A Framework for Ethical Integration of Generative AI in Educational Assessment. *Journal of University Teaching and Learning Practice*, 21(06). https://doi.org/10.53761/q3azde36. **Verified: abstract only.**
- **[Perkins 2025]** Perkins, M., Roe, J., Furze, L., et al. (2025). The AI Assessment Scale Revisited: A Framework for Educational Assessment. *Journal of University Teaching and Learning Practice*, 22(7). https://doi.org/10.53761/rrm4y757 ; https://arxiv.org/abs/2412.09029. **Verified: abstract only.**
- **[Corbin 2025]** Corbin, T., Dawson, P., & Liu, D. (2025). Talk is cheap: why structural assessment changes are needed for a time of GenAI. *Assessment & Evaluation in Higher Education*, 50(7), 1087–1097. https://doi.org/10.1080/02602938.2025.2503964. **Verified: abstract only.**
- **[Liu & Bridgeman 2023/2025]** Liu, D., & Bridgeman, A. (2023, updated 2025). What to do about assessments if we can't out-design or out-run AI? *Teaching@Sydney*, University of Sydney. https://educational-innovation.sydney.edu.au/teaching@sydney/what-to-do-about-assessments-if-we-cant-out-design-or-out-run-ai/. **Verified: full text.**
- **[UTS CIC 2023]** UTS Connected Intelligence Centre. (2023, updated 2024). Assessment reform for the age of artificial intelligence (description of TEQSA report; Lodge, Howard, Bearman, Dawson, lead team). https://cic.uts.edu.au/assessment-reform-for-the-age-of-artificial-intelligence/. **Verified: landing page / secondary.** The TEQSA PDF itself (https://www.teqsa.gov.au/sites/default/files/2023-09/assessment-reform-age-artificial-intelligence-discussion-paper.pdf) timed out and was **not opened**.
- **[QAA 2023]** Quality Assurance Agency for Higher Education. (2023, July 31). Reconsidering assessment for the ChatGPT era: New QAA advice published. https://www.qaa.ac.uk/news-events/news/reconsidering-assessment-for-the-chatgpt-era-new-qaa-advice-published. **Verified: full text of the news release only** (the advice document was not opened).
- **[Sotiriadou 2020]** Sotiriadou, P., Logan, D., Daly, A., & Guest, R. (2020; online 2019). The role of authentic assessment to preserve academic integrity and promote skill development and employability. *Studies in Higher Education*, 45(11), 2132–2148. https://doi.org/10.1080/03075079.2019.1582015. **Verified: abstract only.**
- **[Richter & Dodd 2025]** Richter, S., & Dodd, P. (2025, Oct 2). The case for oral exams in the age of AI. University of Auckland News (first published in *The Conversation*). https://www.auckland.ac.nz/en/news/2025/10/02/the-case-for-oral-exams-in-the-age-of-ai.html. **Verified: full text.**
- **[Barba & Stegner 2026]** Barba, L. A., & Stegner, L. (2026). The Conversational Exam: A Scalable Assessment Design for the AI Era. arXiv:2601.10691 (journal ref: *Computer*, 59(6), 2026). https://arxiv.org/abs/2601.10691. **Verified: abstract only.**

### RQ4: AI literacy
- **[Long & Magerko 2020]** Long, D., & Magerko, B. (2020). What is AI Literacy? Competencies and Design Considerations. *CHI '20*. https://doi.org/10.1145/3313831.3376727. **Verified: abstract only.**
- **[UNESCO 2024]** Miao, F., Shiohira, K., & Lao, N. (2024). *AI competency framework for students*. UNESCO. https://unesdoc.unesco.org/ark:/48223/pf0000391105 ; summary page: https://www.unesco.org/en/articles/what-you-need-know-about-unescos-new-ai-competency-frameworks-students-and-teachers. **Verified: landing page only** (the full PDF could not be opened).
- **[DEC 2025]** Digital Education Council. (2025, Mar 3). Digital Education Council AI Literacy Framework. https://www.digitaleducationcouncil.com/post/digital-education-council-ai-literacy-framework. **Verified: landing page only** (the full report requires registration).
- **[Kelly 2025]** Kelly, R. (2025, Mar 31). Digital Education Council Defines 5 Dimensions of AI Literacy. *Campus Technology*. https://campustechnology.com/articles/2025/03/31/digital-education-council-defines-5-dimensions-of-ai-literacy.aspx. **Verified: full text.**
- **[EC 2026]** European Commission. (2026, June 18). New AI Literacy Framework helps schools prepare learners for the age of artificial intelligence. https://education.ec.europa.eu/node/3537. **Verified: full text of the news page.**
- **[AILit 2026]** AI Literacy Framework (EC–OECD) site. Empowering Learners for the Age of AI: AI Literacy Framework. https://ailiteracyframework.org/blog/empowering-learners-for-the-age-of-ai-literacy-framework/. **Verified: landing page only.**
- **[Shoufan & Esmaeil 2026]** Shoufan, A., & Esmaeil, A.-A.-A. (2026). AI Hallucination from Students' Perspective: A Thematic Analysis. arXiv:2602.17671 (preprint). https://arxiv.org/abs/2602.17671. **Verified: abstract only.**

### RQ5: South Asia / Nepal
- **[Ren 2026]** Ren, J. (2026, July). *AI Education Policy: Strategies to Balance Digital Equity, Pedagogical Integrity, and Workforce Alignment for Nepal's Higher Education*. Institute for Integrated Development Studies (IIDS), Kathmandu (summer intern paper). https://iids.org.np/wp-content/uploads/2026/09/Jeffrey-Ren_Artificial-Intelligence-Policies-within-Higher-Education-1.pdf. **Verified: full text.**
- **[Prasain 2025]** Prasain, K. (2025, Aug 16). Nepal rolls out ambitious AI policy. *The Kathmandu Post*. https://kathmandupost.com/money/2025/08/16/nepal-rolls-out-ambitious-ai-policy. **Verified: full text.**
- **[Sherma 2024]** Sherma, A. B. (2024). ChatGPT's Impact on Students' Writing: Lessons Learned from Nepali Undergraduate Students. *Journal of NELTA*, 29(1), 83–96. https://doi.org/10.3126/nelta.v29i1.72636. **Verified: abstract only.**
- **[Bhatta 2026]** Bhatta, R. P. (2026). Understanding the Adoption and Perceptions of Generative AI in Higher Education: Insights from Undergraduate Science Students in FWU, Nepal. *Contemporary Research: An Interdisciplinary Academic Journal*, 9(1), 362–379. https://doi.org/10.3126/craiaj.v9i1.96138. **Verified: abstract only.**
- **[Rawal 2025]** Rawal, S. B. (2025). The Role of ChatGPT in Enhancing Academic Performance at University Level: Opportunities, Challenges, and Ethical Implications. *AMC Multidisciplinary Research Journal*, 4(1), 27–37. https://doi.org/10.3126/amrj.v4i1.78674. **Verified: abstract only.**
- **[Hasib & Islam 2025]** Hasib, M., & Islam, M. S. (2025). How University students in Bangladesh engage with ChatGPT: A qualitative study. *PLOS ONE*, 20(9), e0333089. https://doi.org/10.1371/journal.pone.0333089. **Verified: abstract only.**
- **[Abbas 2024]** Abbas, M., Jam, F. A., & Khan, T. I. (2024). Is it harmful or helpful? Examining the causes and consequences of generative AI usage among university students. *International Journal of Educational Technology in Higher Education*, 21. https://doi.org/10.1186/s41239-024-00444-7. **Verified: abstract only.** The abstract does not name the country of the sample.
- **[HEC Pakistan 2026]** Higher Education Commission, Pakistan. (2026). *Framework on Use of Generative AI (GenAI) Tools in Higher Education Institutes (HEIs) 2026*. https://www.hec.gov.pk/english/policies/Documents/Framework-Gene-AI.pdf. **Verified: full text.**
- **[PTI/The Week 2025]** PTI. (2025, May 28). AI-generated work should be disclosed to ensure transparency: IIT Delhi to students, faculty. *The Week* (wire). https://www.theweek.in/wire-updates/national/2025/05/28/des31-iit-ai-guidelines.html. **Verified: full text** (news report).
- **[Careers360 2026]** Sachdeva, S. (2026, Apr 13). No UGC framework, no scope of AI-free assignments; teachers rethink class assessment with viva voce. *Careers360*. https://news.careers360.com/no-ugc-rules-ai-chatbot-chatgpt-nlsiu-bangalore-delhi-university-du-hnlu-amu-shiv-nadar-add-viva-voce-oral-test-policy-assignment/amp. **Verified: full text** (news report).

---

## 9. Gaps and sources located but not opened (not cited above)
- **Jisc**, *Embracing Generative AI in Assessments: A Guided Approach* (Aug 2024) and *Student perceptions of AI 2025*: both sites blocked automated access, so the claims are not used.
- **HEPI**, *Student Generative AI Survey 2025*: blocked, so not used.
- **TEQSA PDFs** (2023 discussion paper; 2025 *Enacting assessment reform in a time of AI*): timed out, so the propositions are not summarised.
- **Deng et al. (2025)**, *Computers & Education* 227:105224 meta-analysis: metadata only, no abstract or effect sizes read, so not used.
- **EDUCAUSE** AI literacy resources and **UCL** assessment categories: not opened.
- **UGC Nepal**: no AI guidance found. **UGC India**: no primary AI rule located; reports refer to the 2018 plagiarism regulations.
- **Evidence gaps:**
  - No controlled studies of viva workload at scale.
  - No higher-education RCTs on teaching verification.
  - No Nepal studies measuring learning outcomes or misconduct.
