# The full picture

A month later, the same Request Log becomes tracking, analytics and a report. This is a demonstration with made-up data.

## Track

Flows update a **Status** column in the log, so no request is lost in the inbox.

| Course | Category | Status |
|---|---|---|
| BIT 201 | Extension | Done |
| MBA 510 | Meeting | Pending |
| BSCS 110 | Grade query | Done |

## Analytics

A pivot chart of requests by category and course, plus Gemini in Sheets: *"Which course has the most extension requests?"*

## Reporting

A second flow writes a monthly summary for the Head of Department:

**On a schedule** → **Get sheet contents** → **Create with Gemini** → a Google Doc with the month's summary.
