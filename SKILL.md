---
name: bug-report
description: |
  Turns a vague complaint into a reproducible bug report: a title as component and symptom, environment, numbered repro steps, expected vs actual, frequency, severity, evidence and suspected area.
  Asks for missing facts instead of guessing them, and runs a checker that lints the report file.
  Use when someone says "bug report", "write up this bug", "it's broken", "reproduce this", "file a bug" or pastes a vague complaint about software.
metadata:
  version: "1.0.0"
---

# Bug report

## Why it exists
A complaint such as "checkout is broken" cannot be fixed. The person who fixes it needs the version, the steps that trigger it, what should have happened, what happened, how often, and how bad it is. Each missing piece costs a round trip with the reporter, and a guessed piece sends the fix to the wrong place.

This skill makes the report complete before it leaves the reporter's hands. It is strict about the form and careful about the facts. When a fact is missing, the report says so and asks for it.

The same complaint can come from a customer, a colleague or a test run, and each arrives with a different amount of detail. The skill gives every one of them the same shape, so the triage step can compare reports side by side and spot duplicates.

Two things separate a usable report from a complaint:
- **Reproducible steps.** A numbered path from a clean start that a second person can follow on their own machine.
- **A visible gap.** Expected and actual differ, and each one is what was seen or promised, not what was feared.

## Working rules
- The report is for the person who will fix the bug. It is not a complaint and not a pitch.
- Facts come from the reporter, from logs, or from a run you did yourself. Never invent a version, a step, a log line or a count.
- Ask at most five questions in one batch. Then draft with the answers, and keep a visible placeholder for anything still unknown.
- Keep the section order fixed so the checker and the reader find things in the same place.
- Plain words. No em or en dashes in any report text.
- A bug report asks questions. A fix or a decision is not part of it, and the report should say so when a reader asks for one.
- Write for a reader who has never seen the product today. Name the screen, the button and the field as the product labels them.
- A report is a snapshot. Add the date and the build it was observed on, so a later reader can tell whether it still applies.
- Do not turn the report into a fix plan. The suspected area points, the fixer decides.
- Keep one copy of each fact. If the environment and the steps both name the version, the version lives in the environment and the steps refer to it.
- Quote a message exactly, including punctuation and capitals, because the exact words are what people search for later.

## How to work
1. **Restate the complaint** in one sentence, in the reporter's words, with the product named.
2. **Pull the facts you already have**: product, version or build, platform, account type, the last thing the reporter did. Note which fields are empty.
3. **Ask for what is missing.** Use `references/questions-to-ask.md`. Put the questions in one message. Skip any question whose answer you already have.
4. **Write the repro steps.** Start from a clean state (fresh login, empty cart, new profile). Number each action the way a user would perform it. Stop at the step where the failure shows.
5. **Write expected and actual.** Expected is what the product promises or what the reporter reasonably expects, with a source when one exists. Actual is what was seen, quoted exactly where it is a message or a value.
6. **Set frequency and severity.** Frequency is a count from the reporter or from your own runs. Severity comes from `references/severity-and-frequency.md`, and the reason is written down on its own line.
7. **List evidence and suspected area.** Name each log, screenshot or recording by file name. If none exists, keep the placeholder and say what to capture. The suspected area is a hypothesis, and the report says so.
8. **Check and fix.** Save the report as `report.md` and run `python -I scripts/check_bugreport.py report.md`. Fix every FAIL. Decide each WARN and write down why you kept it. Run again until there are no FAILs and the score is at least 90.
9. **Hand off.** Return the report and the open questions, so the reporter knows which answers would make the next pass complete.
10. **Re-check when facts arrive.** When the reporter answers, update only the fields those answers touch, run the checker again, and note which WARN lines went away.

## Output spec
- `report.md` with the title as the first H1, in the form `component: symptom`, then these sections in this order: `## Environment`, `## Steps to reproduce`, `## Expected result`, `## Actual result`, `## Frequency`, `## Severity`, `## Evidence`, `## Suspected area`.
- Severity is one word from critical, high, medium or low on the first line of its section, followed by a `Reason:` line.
- Frequency starts with a count or a frequency word such as always, often, sometimes, rarely, once or intermittent.
- Evidence lists file names, or keeps a `[MISSING: what to capture]` placeholder.
- Severity and frequency sit in their own sections, so a triage view can read them without parsing the steps.
- Checker output: the score, and any WARN kept with one sentence on why.
- Both samples live in `scripts/examples/`. The good sample scores 100. The bad sample scores in the 50s because it has a one-word title, one step, the same expected and actual, an unknown severity word and an empty frequency.

## 1. One bug per report
Two symptoms in one report get fixed unevenly, and one of them gets lost. If the reporter describes two failures, write two reports and link them.
Before: "Checkout is broken and the profile page is slow."
After: two reports, "Checkout: discount code ignored with two items" and "Profile: page takes over 10 seconds to load", each with its own steps.

## 2. The title is component and symptom
The title is the first H1 in the form `component: symptom`. The component is the screen, service or feature. The symptom is what goes wrong, in a short phrase.
Before: "# Checkout is broken"
After: "# Checkout: total ignores the discount code when the cart has two items"

## 3. The environment names a version or build
A bug that does not reproduce on the next build is often already fixed. Write the version, build or commit, then the platform and the account type.
Before: "Environment: latest version, my laptop."
After: "App version 4.12.0 (build 881), Chrome 131 on Windows 11, guest checkout."
If the reporter does not know the version, ask for it. Do not write "latest".

## 4. Steps start from a clean state and are numbered
Each step is one action a user takes. The first step sets the start point, such as a fresh login or an empty cart. The last step is where the failure shows.
Before: "Go to checkout and try the code."
After: "1. Open the store home page in a new private window. 2. Add the blue jacket to the cart. 3. Enter SPRING15 in the discount field. 4. Click Apply."
The checker needs at least two numbered steps. One step is a note, not a repro.

## 5. Expected and actual must differ
If the two sections read the same, the report does not say what is wrong. Expected is the correct behaviour. Actual is the observed behaviour.
Before: "Expected: it should work. Actual: it should work."
After: "Expected: the total drops by 15 percent to 88.40 EUR. Actual: the total stays at 104.00 EUR and no discount line appears."

## 6. Actual is observed, not guessed
Write what the screen, log or response showed. Quote the message text and the status code. Words such as "probably", "seems" and "maybe" belong in the suspected area, not here.
Before: "Actual: the server is probably rejecting the code."
After: "Actual: the page shows no error, and the discount endpoint returns 422 with body 'code not applicable'."

## 7. Frequency is a count
A count tells the fixer how much signal they have. Use the reporter's runs or your own. Write "not yet reproduced" when no run has been done.
Before: "Frequency: happens a lot."
After: "Frequency: 9 of 10 attempts failed, and the same result happened on a second device."

## 8. Severity comes from the list, with a reason
Pick one of critical, high, medium or low. The reason says which rule applied. The rule is impact on users first, then workaround and reach. See `references/severity-and-frequency.md`.
Before: "Severity: urgent!!"
After: "Severity: high. Reason: guests pay full price on every discounted order and have no workaround."

## 9. A reporter's claim is not the severity
If the reporter says "this loses all our data" and the repro shows a cosmetic glitch, the severity follows the repro. Write both: the claim in the reason, and the level the repro supports.
Before: "Severity: critical (reporter says data loss)."
After: "Severity: medium. Reason: the repro shows a wrong label on export; reporter also reports data loss, not reproduced, asked for the file."

## 10. Evidence is named or marked missing
Each log, screenshot or recording is named by file. If nothing exists, keep the placeholder and say what to capture, so the reporter knows what to send.
Before: "Evidence: see attached."
After: "Evidence: console log checkout-console.txt, lines 40 to 52. Missing: screen recording of steps 3 to 5, requested from reporter."
The checker warns while a `[MISSING` placeholder is in place. That is correct until the item arrives.

## 11. Ask, do not guess
When a required fact is missing, ask for it. Do not fill it from a similar bug, from a guess about the stack, or from the last report you read. Ask in one batch, and list what each answer unlocks.
Before: report written with "Version: 4.x (assumed)".
After: a question, "Which app version and build is shown under Settings > About?", and the version field left as `[MISSING: version and build from reporter]`.

## 12. The suspected area is a hypothesis
Pointing to a module helps the fixer, but a wrong pointer wastes time. Label it as a hypothesis and say what would confirm or rule it out.
Before: "Suspected area: the discount service has a bug."
After: "Suspected area: discount validation when the cart holds more than one line item. Hypothesis only. A single-item cart with the same code should work; if it does not, rule this out."

## 13. Keep the reporter's words for facts
Quote the reporter when they describe what they did, and mark it as theirs. Do not turn "I clicked it twice and it went weird" into a confident step you have not verified.
Before: "Steps: user clicks Apply twice and the cart is corrupted."
After: "Steps: 4. Click Apply. Reporter also says they clicked Apply twice; not yet reproduced with two clicks."

## 14. Remove placeholders before handoff
TBD, TODO, TBC, lorem and xxx markers must be resolved or moved into the open questions. The checker warns on each one. A `[MISSING` marker in evidence is the one allowed placeholder, and only while the item is still outstanding.
Before: "Reason: TBD"
After: "Reason: guests pay full price on every discounted order; no workaround found."

## When not to act
- The request is a question about how the product should work, not a fault. Answer the question, or point to the documentation, and do not file a bug.
- The reporter has already filed a report that matches the symptom. Link to it and add any new facts as a comment, rather than writing a second report.
- The problem is in a third-party service you have no access to. Write the report for their support channel, using their terms, and say which fields you could not verify.
- The reporter asks for a root cause or a fix. Say that a report is the step before a fix, and offer to add a suspected area and a repro.
- The complaint is about a feature the team has decided to remove or change. Confirm the decision first, then file the difference as a request, not a bug.

## What to return
- The report in the section order above, or the path to `report.md`.
- The checker score, for example "Score: 93/100", and each WARN kept with one sentence on why.
- The questions still open for the reporter, in one list.
- One line naming the fact that would change the severity most, if it turned out differently.
- The list of files to attach or capture, with the person who has each one.
- The title as it should appear in the tracker, so the report and the ticket match.

## References
- `references/field-layout.md`: the markdown layout the checker reads, with a filled example that is invented for illustration.
- `references/severity-and-frequency.md`: severity levels with the rule for picking one, and the frequency scale.
- `references/questions-to-ask.md`: the questions to send when a report is missing facts, grouped by field, with what each answer unlocks.
- `scripts/check_bugreport.py`: dependency-free checker for a markdown report. Run `python -I scripts/check_bugreport.py report.md`. Samples are in `scripts/examples/`.
