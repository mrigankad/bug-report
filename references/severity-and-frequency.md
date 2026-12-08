# Severity and frequency

## How to pick a severity

Start from the impact on users, then adjust for workaround and reach. Take the highest level that a reasonable reproduction supports. Write the rule on the Reason line.

| Level | Use when | Typical examples |
|---|---|---|
| critical | Data is lost or exposed, a security control fails, or a core flow is blocked for all users with no workaround | Orders saved to the wrong account, login fails for everyone, payment step returns errors for every card |
| high | A core flow is blocked or gives wrong money or data for a group of users, and no workaround is practical | Discount ignored for multi-item carts, export drops rows, a report shows last month's totals as current |
| medium | A core flow works but a secondary feature fails, or the main flow has a workaround that takes real effort | Filter resets on refresh, a notification arrives late, a saved view cannot be renamed |
| low | Cosmetic, text or layout problems, or a rare edge case with an easy workaround | Typo in a label, a button misaligned on a narrow screen, a tooltip shows twice |

## Adjustments

- **Workaround.** A one-click workaround moves the level down one step. No workaround moves it up one step, if the first two rows already fit.
- **Reach.** One user in one account is one step lower than the same bug seen by many accounts. Count the reach the repro shows, not the reach the reporter fears.
- **Reporter's claim.** If the reporter says "data loss" and the repro shows something smaller, use the repro level. Write the claim in the Reason line and say it is not reproduced.
- **Not yet reproduced.** Set the level from the reporter's description, mark it as provisional in the Reason line, and ask for the steps that would confirm it.

## Frequency scale

Write a count when you can. The word is a fallback.

| Word | Meaning | Count to write |
|---|---|---|
| always | Every attempt fails | 5 of 5, or 10 of 10 |
| often | Most attempts fail | 7 of 10 |
| sometimes | About half of attempts fail | 4 of 10 |
| rarely | A few attempts fail | 1 of 10 |
| once | Seen one time, not repeated | 1 of 1, and say it did not repeat |
| intermittent | Cannot be predicted from the steps | Count over a stated number of runs |

When you run the steps yourself, state the number of runs and the machines. Two machines with 5 runs each is stronger than one machine with 10.

## Checks before you save

- The severity word is one of critical, high, medium, low. Nothing else.
- The Reason line says which rule applied, in one sentence.
- Frequency has a number or one of the frequency words above.
- If a level was set from a claim and not from a repro, the Reason line says so.
