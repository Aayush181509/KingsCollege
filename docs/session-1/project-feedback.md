# Build A: project feedback assistant

Students submit their project through a Google Form with their slides attached. For each submission, the flow compares the slides with **your rubric**, logs a draft assessment in a Sheet, and drafts feedback for you to check.

```
Form response → Ask Gemini (slides + rubric) → Add a row (marks Sheet) → Draft an email to the student
```

!!! warning "Gemini suggests; you mark"
    Gemini gives a level and evidence for each rubric criterion. It does **not** give a final mark. You fill in the *Teacher mark* column and send the feedback yourself.

## Practice files

Make copies of the practice files (links shown on screen). They use made-up students:

- **Project submission (practice)** Form: name, email, group, project title, slides (file upload)
- **Project rubric** Doc: criteria and levels
- **Project marks (practice)** Sheet
- Three sample project decks: strong, average and weak

## Build the flow

1. **New flow** → starter **When a form response comes in** → choose your copy of the Form.
2. Add **Ask Gemini** → paste prompt A1 → add two sources: the uploaded slides (form answer) and the *Project rubric* Doc.
3. Add **Add a row** → *Project marks* Sheet → after last data row → date, student, email, group, title, file link, Gemini assessment, Teacher mark (leave blank), Status = To review.
4. Add **Draft an email** → To: the student's email → Body: the "Feedback to student" part of Gemini's answer.
5. Name the flow "Project feedback" and switch it **on**. Submit the three sample projects through your Form.

!!! info "If Gemini cannot read the uploaded slides"
    Use the starter **When an item is added to a folder** on the Form's upload folder instead, and ask students to put their name and group in the file name. Ask students to upload **PDF or Google Slides**.

## Prompt A1

```text
You are helping a college teacher give feedback on a student project. The rubric is in the attached rubric document. The student's slides are in the attached file. For each rubric criterion, give: Level (use the rubric's own levels), Evidence (what in the slides supports this, with slide numbers), and one specific improvement. Then write: Summary (3 sentences on what the project does); three viva questions that would check whether the student understands their own project; and Feedback to student (5-6 polite, specific sentences). Do not give a final mark. If the slides do not cover a criterion, say "Not found in slides" rather than guessing.
```

The **viva questions** are the most useful part: they help you check that the student understands the work they submitted.

Next: [Check before you trust](check.md).
