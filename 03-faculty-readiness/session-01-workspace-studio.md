# Faculty AI Training — Session 1: Your first automated workflow

**When:** Monday 2026-12-21, 2 hours. **Who:** about 35–40 faculty, own laptops, @westcliff.edu accounts (discovery Round 10). [ESTIMATE: user]
**Tool:** Google Workspace Studio, available on the Westcliff Education accounts. [ESTIMATE: user] Studio is listed in all three Google Workspace for Education editions. [VERIFIED: R-023]
**Outcome:** every participant leaves with **one working flow** they built and tested, and a clear view of what the rest of the series covers.

Step and starter names below are as written in Google's Studio guide, checked 2026-12-20. [VERIFIED: R-023] Google changes these often; rebuild every demo flow the evening before.

## 1. Why this session is scoped to one flow

The faculty development scope (`README.md`) runs from designing teaching to analytics and reporting. That is a series, not one sitting. A 2-hour session where everyone builds and tests one flow gives faculty a working result and a reason to come back. Watching a long tour of features does neither. Analytics and reporting are shown only as a closing demo and taught in later sessions (§7).

## 2. Three rules taught first

1. **A person approves every output.** Flows draft; faculty send. Use "Draft an email", not "Send an email", for anything that reaches students. This matches the automation principle in `09-automation/README.md`.
2. **Student data stays in the Westcliff account.** Studio runs inside the Westcliff Workspace. Do not paste student names, grades or records into personal AI accounts (personal ChatGPT, personal Claude, personal Gmail). [ASSUMPTION: follows Westcliff data rules; see A-013]
3. **Check what Gemini writes.** Google's guidance: Gemini does not know about the other steps in a flow, so give it the context in the prompt, and send anything external to a draft for review first. [VERIFIED: R-023]

## 3. Run of show (120 minutes)

| Time | Block | What happens | Slide |
|---|---|---|---|
| 0–10 | Welcome, goal, three rules | Why automate; the series; what never goes into AI | 1–4 |
| 10–15 | Poll | "Which repeated task eats your week?" Show of hands or a quick Form | 5 |
| 15–30 | Concepts and live demo | Starter, steps, Gemini steps, variables, Check if. Presenter runs the finished Flow 1 | 6–9 |
| 30–40 | Setup check | Everyone opens studio.workspace.google.com with the @westcliff.edu account and makes copies of the practice Form and Sheet | 10 |
| 40–75 | Guided build | Everyone builds Flow 1, step by step, with the presenter | 10 |
| 75–90 | Test and evaluate | Three test submissions; check the Sheet, the Chat message and the draft; fix the prompt | 11 |
| 90–100 | Build your own | Pick a recipe from the task menu or from the poll | 12 |
| 100–115 | The full picture (demo) | The same request log carried through tracking, analytics and reporting; then ChatGPT Projects and Claude | 13–14 |
| 115–120 | Homework and feedback | Automate one real task before session 2; feedback form | 15 |

With 35–40 people, have **2–3 helpers** (AI-proficient faculty or student interns) walking the room from minute 30. Seat people in pairs so one can help the other.

## 4. Flow 1 — Student request log

A student fills in a Form (extension, meeting, grade query). The flow sorts and summarises it, logs it, flags urgent ones and drafts a reply for the teacher to check.

| # | Studio item | Setting |
|---|---|---|
| Starter | **When a form response comes in** | Form: *Student Request (practice)* |
| 1 | **Ask Gemini** | Prompt below. Sources: Web only is not needed; leave default |
| 2 | **Add a row** | Sheet: *Request Log (practice)*, after last data row: date, student email, course, request, Gemini output, Status = Pending |
| 3 | **Decide** | "Does this request need an answer within 48 hours?" |
| 4 | **Check if** | Decide result is true |
| 4a | **Notify me in Chat** | "Urgent student request: {course} – {summary}" |
| 5 | **Draft an email** | To the student's email; Gemini's suggested reply; teacher reviews in Gmail Drafts |

**Ask Gemini prompt (copy into the handout):**

> You are helping a college teacher sort student requests. Here is one request from a Google Form: {form response}. Reply in exactly three lines:
> Category: Extension, Meeting, Grade query or Other.
> Summary: one sentence, no more than 25 words.
> Suggested reply: two polite sentences acknowledging the request. Do not promise anything and do not invent dates or details.

**Practice files to prepare before the session:**
- *Student Request (practice)* Form: Name, Email, Course, Request type, Details, Needed by (date).
- *Request Log (practice)* Sheet with column headers matching step 2.
- Share both as "make a copy" links. Test the copy links with a non-owner account first, because copying a Form that is linked to a Sheet can behave differently from copying a Doc.
- Fill in the three test inputs (§5) on a slip or in the handout.

## 5. Test and evaluate (the "execute and evaluate" stage)

Each person submits three test responses to their own Form:
1. **Normal:** extension request, due in 2 weeks.
2. **Urgent:** meeting request needed tomorrow.
3. **Messy:** vague text, a missing course, mixed Nepali and English.

Check: Did a row appear? Is the category right? Did only the urgent one reach Chat? Is the draft polite and free of invented dates? If not, change the prompt and run again. Record what you changed. That habit is the core of session 2.

## 6. Task menu for "build your own"

| Task | Starter | Steps |
|---|---|---|
| Weekly digest of student emails | On a schedule (Friday 4 pm) | Recap unread emails, Notify me by email |
| Course feedback summary | When a form response comes in | Summarize, Add a row |
| New file shared with the department | When an item is added to a folder | Summarize, Post in a space |
| Assignment deadline reminder | On a schedule | Get sheet contents, Repeat for each, Draft an email |
| Meeting notes to actions | When meeting outputs are ready | Extract (action items), Create a task |
| Label emails from the program office | When I get an email | Decide, Check if, Add or remove labels |

[VERIFIED: R-023] for the starter and step names. The recipes themselves are untested; build each one before showing it.

## 7. The series (the closing demo shows all of it)

One running example, the student request log, carries through every session, so each one builds on the last. Session spacing: every 2–4 weeks, 60–90 minutes, with homework between. [ASSUMPTION: A-017] Discovery Round 05 recorded workshops every 3 months; that is too slow for a skills series.

| Session | Stage | Skills | Tools |
|---|---|---|---|
| 1 (this one) | Design, develop | Starters, steps, Gemini steps, one flow | Workspace Studio |
| 2 | Execute, evaluate | Test cases, prompt fixing, run history, failure handling | Workspace Studio |
| 3 | Track | A clean log Sheet, status columns, updating rows from flows | Studio "Update rows", Sheets |
| 4 | Analytics | Pivot tables and charts, Gemini in Sheets, a simple dashboard | Sheets, Looker Studio |
| 5 | Reporting | Scheduled report to the Head of Department, slides from data | Studio "On a schedule", "Get sheet contents", "Create with Gemini" |

**Closing demo script (15 minutes):**
1. *Track* (2 min): open a Request Log with a month of sample rows (made-up data, no real students).
2. *Analytics* (3 min): a pivot chart of requests by category and course; ask Gemini in Sheets "Which course has the most extension requests?"
3. *Reporting* (3 min): run a prepared Flow 2 (On a schedule, Get sheet contents, Create with Gemini) that writes a monthly summary Doc for the Head of Department.
4. *Beyond Google* (7 min): the same monthly summary task in other assistants:
   - **ChatGPT Projects:** a project with the course outline and instructions; available on free accounts with up to 5 files per project. [VERIFIED: R-024]
   - **Claude:** Projects (shared files and instructions), an artifact that turns the sample Sheet into an interactive chart, and Cowork (paid plans, works with files on the computer). [VERIFIED: R-024] Confirm the features on the presenter's own account before the session; sources disagree on which plans have Cowork on web versus desktop.
   - Message: Workspace Studio is the default for faculty work because data stays in the Westcliff account. Other assistants are for course design and writing, using no student data.

## 8. Known limits to say out loud

- A flow can wait at most 14 days with "Wait until". [VERIFIED: R-023]
- Gmail "Send a reply" and Drive copy or move need approval when the run includes people outside the organization. [VERIFIED: R-023]
- "Ask a Gem" steps can no longer be added; Google says to use Ask Gemini instead. Do not teach Gems in flows. [VERIFIED: R-023]
- Under-18 school accounts cannot use AI steps, so do not share AI flows with such students. [VERIFIED: R-023]
- Google lifts some usage limits for a promotion; per-user limits apply later. [ASSUMPTION] Check the current limits before session 2.

## 9. Checklist for the evening before

- [ ] Build Flow 1 and Flow 2 from scratch on a faculty (non-admin) @westcliff.edu account; run all three test inputs.
- [ ] Test the "make a copy" links from a second account.
- [ ] Prepare the sample month of Request Log data (made-up names).
- [ ] Prepare the ChatGPT Project and the Claude project with the same outline file; log in on the presenting laptop.
- [ ] Print the handout (one per pair is enough) and put the PDF link on the first slide.
- [ ] Brief the helpers on Flow 1.
- [ ] Prepare the feedback Form (3 questions: useful? what next? which task will you automate?).
