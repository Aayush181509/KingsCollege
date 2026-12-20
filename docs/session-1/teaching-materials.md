# Build B: teaching materials from a chapter

Drop one chapter or syllabus into a Drive folder. The flow writes a **quiz with answers** and **class activities**, and adds the chapter to your **course notebook** in NotebookLM for maps, infographics and slides.

```
New file in folder → Ask Gemini (key ideas)
                   → Ask Gemini (quiz)       → Create a doc
                   → Ask Gemini (activities) → Create a doc
                   → Add a source to Gemini Notebook → Notify me by email
```

## Set up (5 minutes)

1. In Google Drive, create a folder called **Teaching materials – inbox**.
2. In NotebookLM, create a notebook for your course, for example **BIT 201 – course notebook**.

## Build the flow

1. Open **studio.workspace.google.com** → **New flow**.
2. Starter: **When an item is added to a folder** → choose *Teaching materials – inbox*.
3. Add **Ask Gemini** → paste prompt B1 → add the new file as the source.
4. Add **Ask Gemini** → paste prompt B2 (quiz) → insert the answer from step 3 where shown.
5. Add **Create a doc** → name "Quiz – " plus the file name → starting content: the answer from step 4.
6. Add **Ask Gemini** → paste prompt B3 (class activities) → insert the answer from step 3.
7. Add **Create a doc** → name "Class activities – " plus the file name → starting content: the answer from step 6.
8. Add **Add a source to Gemini Notebook** → your course notebook → the new file.
9. Add **Notify me by email** → "New teaching materials ready", with links to the two Docs.
10. Name the flow "Teaching materials" and switch it **on**. Drop your chapter into the folder to run it.

!!! info "Why not Create with Gemini?"
    The **Create with Gemini** step is switched off by the Westcliff Workspace admin, so it appears greyed out. **Ask Gemini** followed by **Create a doc** gives the same result: Gemini writes the text, and Create a doc saves it as a Google Doc.

## Prompts

**B1: key ideas**

```text
You are helping a college teacher prepare a class. Read the attached chapter or syllabus. List: (1) 4-6 learning outcomes written as "Students will be able to..."; (2) the 8 most important concepts, each with a one-line explanation; (3) two common student misconceptions. Use only the document. If something is unclear in the document, say so rather than guessing.
```

**B2: quiz and answer key**

```text
Using these learning outcomes and concepts: {key ideas}, write a quiz for undergraduate students: 8 multiple-choice questions (4 options each), 4 short-answer questions and 2 application questions that use a new, realistic scenario. Mark each question Easy, Medium or Hard. Add an answer key with a one-line explanation for each answer. Base every question on the chapter content only.
```

**B3: class activities**

```text
Using these learning outcomes and concepts: {key ideas}, design for a 60-90 minute class: one 10-minute warm-up question, two group discussion tasks with guiding questions, one problem-based activity set in Nepal or a South Asian business or technology context, and a 5-minute exit ticket with 3 questions. Give the time for each activity.
```

Replace `{key ideas}` with the output variable of the Ask Gemini step.

!!! info "Use one chapter, not a whole textbook"
    Results are more focused, the flow runs faster, and copying whole books raises copyright questions.

Next: [NotebookLM](notebooklm.md).
