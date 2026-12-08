# Field layout

Use this layout for every bug report. The checker reads the headings and the first line of each section, so keep the names and the order.

## Layout

```markdown
# Component: symptom in one line

## Environment
- App version: <version and build, from the reporter or from the app's About screen>
- Platform: <OS, browser or device, with versions>
- Account: <role or plan, guest or signed in, region if it matters>
- Other: <feature flags, data set, anything unusual about the setup>

## Steps to reproduce
1. <Start state, such as a fresh login or an empty cart>
2. <One user action>
3. <One user action>
4. <The action that triggers the failure>

## Expected result
<What should happen, with a source if one exists>

## Actual result
<What was seen, with exact messages, status codes or values>

## Frequency
<Count, such as 9 of 10 attempts. Or "not yet reproduced".>

## Severity
<critical, high, medium or low>
Reason: <which rule applied, in one sentence>

## Evidence
- <file name and what it shows>
- [MISSING: <what to capture and who has it>]

## Suspected area
<Module or screen, labelled as a hypothesis, with what would confirm or rule it out>
```

## Field rules

| Field | Must have | Must not have |
|---|---|---|
| Title | Component, colon, symptom | Vague words such as "broken" alone, or a fix |
| Environment | A version or build number | "latest", "my machine" |
| Steps | Two or more numbered actions, clean start | Steps that skip the failing action |
| Expected and actual | Two different statements | The same sentence twice |
| Frequency | A count or a frequency word | "a lot", "sometimes" with no number, when a count is available |
| Severity | One allowed word and a Reason line | Any word outside the list |
| Evidence | File names or a MISSING marker | "see attached" with nothing attached |
| Suspected area | A hypothesis and what would test it | A confident root cause with no run behind it |

## Worked example (invented for illustration)

```markdown
# Export: CSV file drops the last row when the filter is empty

## Environment
- App version: 2.8.3 (build 417)
- Platform: desktop app 2.8.3 on Windows 11
- Account: admin role, 1,204 rows in the table

## Steps to reproduce
1. Open the Reports page and clear every filter.
2. Click Export and choose CSV.
3. Open the file and count the rows.

## Expected result
The file holds all 1,204 data rows plus the header, as shown in the table footer.

## Actual result
The file holds 1,203 data rows. The row with ID 1204 is missing. No error is shown.

## Frequency
Every attempt (4 of 4), on two machines.

## Severity
medium
Reason: the export is complete for all filtered views, and the missing row can be found by checking the count in the footer.

## Evidence
- export-log.txt, lines 88 to 91, shows "rows written: 1203".
- [MISSING: screenshot of the table footer with the count, requested from reporter]

## Suspected area
Row limit in the export writer when the filter is empty. Hypothesis only; a filtered export with 1,000 rows should match, and if it does not, rule this out.
```

Note that the example has no placeholder in the Reason line and keeps the MISSING marker only for the item still outstanding.
