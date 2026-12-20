# Build Flow 1: Student request log

A student fills in a Google Form (extension, meeting or grade query). The flow sorts and summarises the request, logs it, alerts you if it is urgent and drafts a reply for you to check.

```
Form response → Ask Gemini → Add a row → Decide → Check if → Notify me in Chat
                                                           → Draft an email
```

## Step by step

1. Open **studio.workspace.google.com** with your @westcliff.edu account.
2. Make copies of the practice **Form** and **Sheet** (links shown on screen).
3. **New flow** → starter **When a form response comes in** → choose your copy of *Student Request (practice)*.
4. Add **Ask Gemini** → paste the prompt below → insert the form response variable where shown.
5. Add **Add a row** → your *Request Log (practice)* Sheet → after last data row → columns: date, student email, course, request, Gemini output, Status = Pending.
6. Add **Decide** → "Does this request need an answer within 48 hours?" (insert the form response variable).
7. Add **Check if** → condition: the Decide result is true → inside it add **Notify me in Chat**: "Urgent student request: course and summary".
8. Add **Draft an email** → To: the student's email variable → Body: Gemini's suggested reply. It waits in Gmail Drafts.
9. Name the flow "Student request log" and switch it **on**.

## Ask Gemini prompt

Copy this, then replace `{form response}` with the form response variable:

```text
You are helping a college teacher sort student requests. Here is one request from a Google Form: {form response}. Reply in exactly three lines:
Category: Extension, Meeting, Grade query or Other.
Summary: one sentence, no more than 25 words.
Suggested reply: two polite sentences acknowledging the request. Do not promise anything and do not invent dates or details.
```

!!! note "Why this flow first"
    Every teacher gets requests. It uses a starter, a Gemini step, logging, logic and human approval: the whole toolkit in six blocks. The Request Log Sheet it fills can later be tracked, analysed and turned into reports.

Next: [Test and fix](test-and-fix.md).
