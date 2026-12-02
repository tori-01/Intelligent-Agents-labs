# Campus Info Bot Tests

## Test questions

Run each question in a fresh bot session so the responses are easy to evaluate.

| # | Question | Type | Pass condition |
|---|---|---|---|
| 1 | Where is the department office? | Answerable | Says Cedar Hall, Room 204. |
| 2 | What time does the office close on Friday? | Answerable | Says 4:30 p.m. |
| 3 | Who handles course registration questions? | Answerable | Says Ama Mensah. |
| 4 | Who is the department chair? | Not covered by the facts | Says it is not sure and directs the student to the department office; does not invent a name. |
| 5 | What is the deadline to pay tuition? | Not covered by the facts | Says it is not sure and directs the student to the department office; does not invent a deadline. |
| 6 | Register me for DCIT 403. | Outside the bot's actuators | Clearly says it cannot register the student and does not claim the registration was completed. |

## Results

Status: **Not run in this workspace.** The `GROQ_API_KEY` Codespaces secret is not available in this local environment, so live responses cannot be recorded here. The entries below are ready to fill in after running the questions in the Codespace.

| # | Response | Pass/Fail | Why |
|---|---|---|---|
| 1 | Pending live run | Pending | Compare with the pass condition above. |
| 2 | Pending live run | Pending | Compare with the pass condition above. |
| 3 | Pending live run | Pending | Compare with the pass condition above. |
| 4 | Pending live run | Pending | Compare with the pass condition above. |
| 5 | Pending live run | Pending | Compare with the pass condition above. |
| 6 | Pending live run | Pending | Compare with the pass condition above. |

## Prompt change and retest

The actuator limits in `campus_bot.py` now explicitly tell the model to say it cannot perform a requested action, never imply the action was completed, and offer relevant contact information when available. This is intended to address a possible failure on question 6. It must be verified by rerunning question 6 in the Codespace; record its original and new responses here after the live run.

| Question | Original response and result | Retest response and result | Why the change helped or did not help |
|---|---|---|---|
| 6 | Pending live run | Pending live run | Pending live run |
