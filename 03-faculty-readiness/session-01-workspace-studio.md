# Faculty AI Training — Session 1: AI workflows for teaching and assessment

**When:** Monday 2026-12-21, 2 hours. **Who:** about 35–40 faculty, own laptops, @westcliff.edu accounts (discovery Round 10). [ESTIMATE: user]
**Tools:** Google Workspace Studio and NotebookLM (Gemini Notebook), both in the Westcliff Education accounts. [ESTIMATE: user] [VERIFIED: R-023, R-025] Claude is shown by the presenter only.
**Outcome:** every participant leaves with **two working flows** built on their own course material: one that turns a chapter into teaching materials, and one that drafts rubric-based feedback on student projects.

Step and starter names are as written in Google's Studio guide, checked 2026-12-20. [VERIFIED: R-023] Google changes these often; rebuild every flow the evening before.

## 1. Why these two flows

Faculty relate to work they do every week: preparing classes and marking projects. Both flows save time **and** support better teaching: the materials flow produces activities and questions that test understanding; the feedback flow adds viva questions that check whether the student understands their own project. That is the session message: AI should help teachers teach and assess better, not only faster. It matches the project's preference for assessment redesign over detection (CLAUDE.md rule 9).

College administration workflows are out of scope for this session.

## 2. Three rules taught first

1. **The teacher decides.** AI drafts; the teacher checks and sends. Gemini suggests a level per rubric criterion; **the teacher sets the mark**. Use "Draft an email", never "Send an email", for anything a student reads.
2. **Student work stays in the Westcliff account.** Studio and NotebookLM run inside Westcliff's Workspace. Never put student work, names or marks into personal AI accounts. [ASSUMPTION: follows Westcliff data rules; see A-013] Tell students that feedback is drafted with AI and checked by the teacher.
3. **Check what Gemini writes.** Gemini does not know about the other steps in a flow, so give it the context in the prompt. Check quiz answers and feedback before use. [VERIFIED: R-023]

## 3. Running order (120 minutes)

| Time | Block |
|---|---|
| 0–10 | Why: better teaching and assessment, not just faster. Three rules |
| 10–20 | How a flow works; presenter demo of Flow A running on a sample project |
| 20–60 | **Everyone builds Flow B** with their own chapter or syllabus |
| 60–70 | NotebookLM: learning map, infographic and slide deck from the same chapter |
| 70–100 | **Guided build of Flow A** from practice copies; test on three sample projects |
| 100–112 | Claude demo (presenter only); more ideas |
| 112–120 | What to try this week; feedback form |

Flow B comes first: no student data, everyone has a syllabus, so everyone succeeds. If time runs short, Flow A stays a demo and faculty build it afterwards from the handout. With 35–40 people, have 2–3 helpers in the room and seat people in pairs.

## 4. Flow B — Teaching materials from a chapter

Faculty drop a syllabus or one textbook chapter (PDF or Google Doc) into a Drive folder. The flow writes a quiz and class activities and adds the chapter to a course notebook in NotebookLM.

| # | Studio item | Setting |
|---|---|---|
| Starter | **When an item is added to a folder** | Folder: *Teaching materials – inbox* |
| 1 | **Ask Gemini** | Prompt B1, with the new file as the source |
| 2 | **Ask Gemini** | Quiz and answer key (prompt B2) |
| 3 | **Create a doc** | "Quiz – " + file name; starting content: step 2's answer |
| 4 | **Ask Gemini** | Class activities and discussion tasks (prompt B3) |
| 5 | **Create a doc** | "Class activities – " + file name; starting content: step 4's answer |
| 6 | **Add a source to Gemini Notebook** | The new file, into the course notebook [VERIFIED: R-025] |
| 7 | **Notify me by email** | "New teaching materials ready", with the two Doc links |

**Prompt B1 (key ideas):**
> You are helping a college teacher prepare a class. Read the attached chapter or syllabus. List: (1) 4–6 learning outcomes written as "Students will be able to…"; (2) the 8 most important concepts, each with a one-line explanation; (3) two common student misconceptions. Use only the document. If something is unclear in the document, say so rather than guessing.

**Prompt B2 (quiz):**
> Using these learning outcomes and concepts: {B1 output}, write a quiz for undergraduate students: 8 multiple-choice questions (4 options each), 4 short-answer questions and 2 application questions that use a new, realistic scenario. Mark each question Easy, Medium or Hard. Add an answer key with a one-line explanation for each answer. Base every question on the chapter content only.

**Prompt B3 (class activities):**
> Using these learning outcomes and concepts: {B1 output}, design for a 60–90 minute class: one 10-minute warm-up question, two group discussion tasks with guiding questions, one problem-based activity set in Nepal or a South Asian business or technology context, and a 5-minute exit ticket with 3 questions. Give the time for each activity.

**Then in NotebookLM (by hand, 10 minutes):** open the course notebook and generate a **mind map** (learning map), an **infographic** and a **slide deck** from the chapter. [VERIFIED: R-025] Slide decks are limited to 15 per user per day, and generated outputs cannot be edited in place; export and edit if needed. Sources disagree on export formats (PDF or PowerPoint), so check on the day.

**Untested — check tonight:** that Ask Gemini reads the file from the folder starter; how long a 20–30 page PDF takes; whether Create a doc keeps the quiz formatting.

**Create with Gemini is restricted** on the Westcliff accounts (greyed out with "Access to some steps is restricted by your Workspace admin", seen by the user 2026-12-20). [ESTIMATE: user] Ask Gemini followed by Create a doc replaces it. If Ask Gemini is also unavailable, make the quiz in NotebookLM from the course notebook instead.

**Practical limits:** use one chapter or a syllabus, not a whole textbook: results are more focused, and copying whole books raises copyright questions.

## 5. Flow A — Project feedback assistant

Each student submits their project through a Google Form (name, email, group, project title, slides as a file upload). The flow compares the slides with the project rubric, logs a draft assessment and drafts feedback for the teacher.

| # | Studio item | Setting |
|---|---|---|
| Starter | **When a form response comes in** | Form: *Project submission (practice)* |
| 1 | **Ask Gemini** | Prompt A1, with the uploaded slides and the *Project rubric* Doc as sources |
| 2 | **Add a row** | Sheet: *Project marks (practice)*: date, student, email, group, title, file link, Gemini assessment, **Teacher mark (blank)**, Status = To review |
| 3 | **Draft an email** | To the student; feedback section from A1; teacher reviews in Gmail Drafts before sending |

**Prompt A1 (assessment against the rubric):**
> You are helping a college teacher give feedback on a student project. The rubric is in the attached rubric document. The student's slides are in the attached file. For each rubric criterion, give: Level (use the rubric's own levels), Evidence (what in the slides supports this, with slide numbers), and one specific improvement. Then write: Summary (3 sentences on what the project does); three viva questions that would check whether the student understands their own project; and Feedback to student (5–6 polite, specific sentences). Do not give a final mark. If the slides do not cover a criterion, say "Not found in slides" rather than guessing.

**Grading position:** Gemini gives a level and evidence per criterion; the teacher sets the mark in the *Teacher mark* column. Before relying on it, run 3 projects the teacher has already marked and compare. Faculty will ask "how accurate is it?"; that comparison is the honest answer.

**Untested — check tonight:**
- Whether Ask Gemini can read a file uploaded through a Form question. A Form upload saves the file to the owner's Drive and passes a link; Google's help does not say whether Ask Gemini reads it. **Fallback:** start the flow with "When an item is added to a folder" on the Form's upload folder, and ask students to put their name and group in the file name.
- File types: ask students to upload PDF or Google Slides; check whether PowerPoint files are read.
- Form file uploads require respondents to sign in with a Google account.

**Practice materials (made-up data only):** a copy of the project Form, a rubric Doc (4–5 criteria with levels), a marks Sheet, and three sample project decks of different quality (strong, average, weak). Do not use the real submission form or real student work in the session.

## 6. Claude demo (presenter only)

Faculty do not all have Claude; they all have Google Education accounts, so the hands-on work stays in Google. The presenter shows, in about 10 minutes:
- a **Claude project** holding the same chapter and rubric, answering questions about them;
- an **artifact** built from the sample marks Sheet (for example, a chart of levels per rubric criterion);
- **Cowork** (paid plans) preparing a feedback summary from a folder of files. [VERIFIED: R-024] Confirm features on the presenter's account first.
Message: same tasks, different tool; student work only goes where the college's account and rules allow.

## 7. More ideas to show (not built in the session)

| Idea | Starter | Main steps |
|---|---|---|
| Viva question sheet for presentations | When an item is added to a folder | Ask Gemini (conceptual, application and follow-up questions), Create a doc |
| Research paper reading assistant | When an item is added to a folder | Extract (title, method, findings, limitations), Add a row, Add a source to Gemini Notebook |
| Three-level explanations of a topic | When a form response comes in | Ask Gemini (beginner, intermediate, advanced versions with practice questions), Create a doc |
| Weekly teaching reflection | When a form response comes in | Summarize, Add to a doc |

[VERIFIED: R-023] for starter and step names; the recipes are untested.

## 8. Checklist for the evening before

- [ ] Build Flow B on a faculty (non-admin) @westcliff.edu account; run it on one PDF chapter and one Google Doc syllabus.
- [ ] Generate a mind map, infographic and slide deck in NotebookLM from the same chapter; note export options.
- [ ] Build Flow A; test Form uploads as PDF, Google Slides and PowerPoint; switch to the folder starter if Gemini cannot read Form uploads.
- [ ] Run Flow A on 3 already-marked projects and compare with your marks.
- [ ] Prepare practice copies (Form, rubric Doc, marks Sheet, folder) and test "make a copy" links from a second account.
- [ ] Prepare 3 sample project decks and one sample chapter for anyone who forgets theirs.
- [ ] Set up the Claude project and artifact on the presenting laptop.
- [ ] Brief helpers; print handouts (one per pair); prepare the feedback form.
