#!/usr/bin/env python3
"""Lint a bug report written as markdown.

Usage:
    python check_bugreport.py report.md

The layout is in references/field-layout.md. The title is the first H1 and
must read "component: symptom". Sections are matched by keyword: environment,
steps, expected, actual, frequency, severity, evidence, suspect.

Checks: title form, required sections, at least two numbered repro steps,
expected and actual that differ, severity from critical, high, medium, low
with a Reason line, frequency with a count or a frequency word, a version or
build number in the environment, a MISSING placeholder in evidence, and
leftover TBD, TODO, TBC, lorem or xxx markers.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import re

SEVERITIES = ("critical", "high", "medium", "low")
REQUIRED = [
    ("Environment", "environment"),
    ("Steps to reproduce", "steps"),
    ("Expected result", "expected"),
    ("Actual result", "actual"),
    ("Frequency", "frequency"),
    ("Severity", "severity"),
    ("Evidence", "evidence"),
    ("Suspected area", "suspect"),
]
TITLE_RE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9 ./()+&_-]{0,59}): (\S.*)$")
STEP_RE = re.compile(r"^\s*\d+[.)]\s+\S")
VERSION_RE = re.compile(r"(?i)\d+\.\d+|\bbuild\s*\d+|\bv\d+\b")
FREQ_RE = re.compile(
    r"(?i)\b(always|often|sometimes|rarely|once|every|intermittent|intermittently|never"
    r"|\d+\s*(?:of|out of|/)\s*\d+|\d+\s*%)\b"
)
PLACEHOLDER_RE = re.compile(r"(?i)\b(tbd|tbc|todo|lorem|xxx)\b")
REASON_RE = re.compile(r"(?i)^\W*reason\s*:")


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)


def parse(text):
    """Return the first H1 title, a dict of H2 heading -> body lines, and all lines."""
    title = ""
    sections = {}
    cur = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("# ") and not title:
            title = line[2:].strip()
            cur = None
        elif line.startswith("## "):
            cur = line[3:].strip()
            sections[cur] = []
        elif cur is not None:
            sections[cur].append(line)
    return title, sections, text.splitlines()


def section(sections, keyword):
    for key, lines in sections.items():
        if keyword in key.lower():
            return lines
    return None


def content(lines):
    return [ln.strip() for ln in (lines or []) if ln.strip()]


def first_line(lines):
    items = content(lines)
    return items[0] if items else ""


def norm(text):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def severity_word(lines):
    line = re.sub(r"(?i)^\W*severity\s*:\s*", "", first_line(lines))
    m = re.match(r"[a-z]+", line.strip("*_` ").lower())
    return m.group(0) if m else ""


def lint(title, sections, lines, r):
    # Title
    if not title:
        r.add("FAIL", "no title; start the report with an H1 in the form component: symptom")
    elif TITLE_RE.match(title):
        r.add("OK", "title reads component: symptom")
    else:
        r.add("FAIL", f"title '{title[:60]}' is not in the form component: symptom")

    # Required sections present and not empty
    found = {}
    for label, key in REQUIRED:
        body = section(sections, key)
        found[key] = body
        if body is None:
            r.add("FAIL", f"section missing: {label}")
        elif not content(body):
            r.add("FAIL", f"section empty: {label}")
        else:
            r.add("OK", f"{label} present")

    # Repro steps
    steps = [ln for ln in (found["steps"] or []) if STEP_RE.match(ln)]
    if len(steps) >= 2:
        r.add("OK", f"{len(steps)} numbered repro steps")
    else:
        r.add("FAIL", f"fewer than two numbered repro steps (found {len(steps)})")

    # Expected and actual differ
    exp = first_line(found["expected"]) if found["expected"] is not None else ""
    act = first_line(found["actual"]) if found["actual"] is not None else ""
    if not exp or not act:
        r.add("FAIL", "expected or actual is empty, so they cannot be compared")
    elif norm(exp) == norm(act):
        r.add("FAIL", "expected and actual are the same; say what should happen and what happens")
    else:
        r.add("OK", "expected and actual differ")

    # Severity
    sev_lines = found["severity"] or []
    word = severity_word(sev_lines)
    if word in SEVERITIES:
        r.add("OK", f"severity is {word}")
    else:
        r.add("FAIL", f"severity '{word or 'missing'}' is not one of critical, high, medium, low")
    if any(REASON_RE.match(ln.strip()) for ln in sev_lines):
        r.add("OK", "severity has a reason")
    else:
        r.add("WARN", "no Reason line; say which rule picked the severity")

    # Frequency
    if FREQ_RE.search(first_line(found["frequency"])):
        r.add("OK", "frequency has a count or frequency word")
    else:
        r.add("WARN", "frequency has no count or frequency word; say how often, for example 9 of 10")

    # Environment version
    if VERSION_RE.search("\n".join(content(found["environment"]))):
        r.add("OK", "environment names a version or build")
    else:
        r.add("WARN", "no version or build in environment; ask the reporter, do not guess")

    # Evidence
    evidence_text = "\n".join(content(found["evidence"]))
    if "[MISSING" in evidence_text.upper():
        r.add("WARN", "evidence is missing: placeholder kept; attach it before triage")
    else:
        r.add("OK", "evidence is attached or described")

    # Placeholders
    hits = [ln.strip() for ln in lines if PLACEHOLDER_RE.search(ln)]
    if hits:
        r.add("WARN", f"{len(hits)} placeholder line(s) (TBD, TODO, TBC, lorem or xxx); resolve or ask")
    else:
        r.add("OK", "no placeholders left")


def main():
    parser = argparse.ArgumentParser(description="Lint a bug report (.md).")
    parser.add_argument("path", help="report.md")
    args = parser.parse_args()
    r = Report()
    try:
        with open(args.path, encoding="utf-8") as fh:
            text = fh.read()
        title, sections, lines = parse(text)
        lint(title, sections, lines, r)
    except OSError as exc:
        r.add("FAIL", f"could not read report: {exc}")
    for status, msg in r.rows:
        print(f"{status:<5} {msg}")
    ok = sum(1 for s, _ in r.rows if s == "OK")
    warn = sum(1 for s, _ in r.rows if s == "WARN")
    fail = sum(1 for s, _ in r.rows if s == "FAIL")
    print(f"\nScore: {r.score()}/100  (OK {ok}, WARN {warn}, FAIL {fail})")


if __name__ == "__main__":
    main()
