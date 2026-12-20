# How a flow works

Every flow is a **starter**, then **steps** that pass information along.

| Part | Question it answers | Examples |
|---|---|---|
| **Starter** | When does it run? | A form response comes in · an email arrives · every Friday at 4 pm · a file lands in a folder |
| **Steps** | What should happen? | Ask Gemini · Add a row · Draft an email · Notify me in Chat |
| **Logic** | Only sometimes? | Decide (yes or no from Gemini) · Check if · Repeat for each |
| **Result** | What do you get? | A logged row · a draft waiting in Gmail · a Chat message for urgent cases |

!!! note "Variables: the one idea to remember"
    Each step's output becomes a **variable** you can insert into later steps. The form answers, Gemini's summary and the Decide result all travel down the flow this way.

## The building blocks faculty use most

**Starters:** When a form response comes in · When I get an email · On a schedule · When an item is added to a folder · When a sheet changes · Based on a meeting · When meeting outputs are ready

| Group | Steps |
|---|---|
| Gemini | Ask Gemini · Summarize · Extract · Decide · Recap unread emails · Create with Gemini |
| Gmail and Chat | Draft an email · Notify me by email · Add or remove labels · Notify me in Chat · Post in a space |
| Sheets, Docs, Drive and Tasks | Add a row · Update rows · Get sheet contents · Create a doc · Add to a doc · Create a task |
| Logic | Check if · Filter a list · Repeat for each · Wait until (up to 14 days) |

"Ask a Gem" can no longer be added to new flows; use Ask Gemini instead.

## Four habits for reliable Gemini steps

1. **Give it the context.** Gemini only sees what you put in the prompt. Insert the form answers as a variable, and say who you are and what you want.
2. **Ask for a fixed format.** "Reply in exactly three lines: Category, Summary, Suggested reply." Fixed formats are easy to log and to check.
3. **Use the ready-made steps.** Summarize, Extract and Decide already have built-in prompts. Use Ask Gemini only when they do not fit.
4. **Say what it must not do.** "Do not promise anything. Do not invent dates." Then test with a messy input to see whether it obeys.

<small>Starter and step names follow Google's [Guide to Starters & Steps in Workspace Studio](https://support.google.com/workspace-studio/table/17176961) (checked December 2026). Google updates Studio often, so names on screen may differ slightly.</small>
