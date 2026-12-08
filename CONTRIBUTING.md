# Contributing

## Changing a check
1. Edit the check in `scripts/check_bugreport.py`. Keep each check to one status per item: OK, WARN or FAIL.
2. Update the rule in `SKILL.md` and the matching field note in `references/field-layout.md`.
3. Run the checker on both samples. The good sample must still score 100 and the bad one must still score below 60.

## Adding a field
Add the section to the required list in `lint`, and add its keyword to the field table in `references/field-layout.md`. Do not add a second lint path.

## Testing
```sh
python -I scripts/check_bugreport.py scripts/examples/bug.sample.md
python -I scripts/check_bugreport.py scripts/examples/bug.bad.md
```

## Style
Plain words. No em or en dashes in skill text, examples or the checker's messages. Examples are invented, not taken from a client project, and name no company or person.
