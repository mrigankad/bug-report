<p align="center"><img src="assets/logo.png" width="88" alt="bug-report logo"></p>
<h1 align="center">bug-report</h1>
<p align="center">Turns a vague complaint into a reproducible bug report with steps, expected and actual, severity and evidence.</p>
<p align="center"><a href="https://github.com/mrigankad/bug-report/releases"><img src="https://img.shields.io/github/v/release/mrigankad/bug-report?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="bug-report"></p>
## What it does
Turns a vague complaint into a reproducible bug report: a title as component and symptom, environment, numbered repro steps, expected vs actual, frequency, severity, evidence and suspected area. Asks for missing facts instead of guessing them, and runs a checker that lints the report file. Use when someone says "bug report", "write up this bug", "it's broken", "reproduce this", "file a bug" or pastes a vague complaint about software.

## How it works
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

## Install
```sh
git clone https://github.com/mrigankad/bug-report ~/.claude/skills/bug-report
```
Restart Claude Code, then ask for it by name or run `/bug-report`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_bugreport.py scripts/examples/bug.bad.md
```

## The rules (14)
| # | Rule |
|---|---|
| 1 | One bug per report |
| 2 | The title is component and symptom |
| 3 | The environment names a version or build |
| 4 | Steps start from a clean state and are numbered |
| 5 | Expected and actual must differ |
| 6 | Actual is observed, not guessed |
| 7 | Frequency is a count |
| 8 | Severity comes from the list, with a reason |
| 9 | A reporter's claim is not the severity |
| 10 | Evidence is named or marked missing |
| 11 | Ask, do not guess |
| 12 | The suspected area is a hypothesis |
| 13 | Keep the reporter's words for facts |
| 14 | Remove placeholders before handoff |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/field-layout.md` | field layout |
| `references/questions-to-ask.md` | questions to ask |
| `references/severity-and-frequency.md` | severity and frequency |
| `scripts/check_bugreport.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
