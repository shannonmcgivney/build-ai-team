#!/usr/bin/env python3
"""Checks teammate skills before the owner relies on them.

  check_team.py ~/.claude/skills/<teammate> [more folders...]

For each folder with a SKILL.md it checks: front matter with a name that matches the folder
and a description of a useful length with trigger phrases; that it reads the brain file;
that it names its specialty, has a "Done means" line, a "Never" list and an autonomy level; that it's not too long;
and that nothing in it looks like a password, API key, card or ID number.
Prints PASS, WARN or FAIL lines and exits 1 if anything failed. Standard library only.
"""
import os
import re
import sys

SECRET_PATTERNS = [
    (r"\bsk-[A-Za-z0-9_-]{16,}", "an API key (sk-...)"),
    (r"\b(ghp|gho|github_pat)_[A-Za-z0-9_]{16,}", "a GitHub token"),
    (r"\bxox[abposr]-[A-Za-z0-9-]{10,}", "a Slack token"),
    (r"\bAKIA[0-9A-Z]{16}\b", "an AWS key"),
    (r"\bAIza[0-9A-Za-z_-]{30,}", "a Google API key"),
    (r"(?i)\b(password|passwd|api[_ -]?key|secret|token)\s*[:=]\s*\S{6,}", "a password or key value"),
    (r"\b(?:\d[ -]?){13,16}\b", "something shaped like a card number"),
    (r"\b\d{3}-\d{2}-\d{4}\b", "something shaped like an SSN"),
]


def front_matter(text):
    m = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return None
    fm = {}
    for key in ("name", "description"):
        km = re.search(rf"^{key}:\s*(.+?)(?=^[\w-]+:|\Z)", m.group(1), re.S | re.M)
        if km:
            fm[key] = re.sub(r"\s+", " ", km.group(1)).strip().strip("\"'")
    return fm


def check(folder):
    results = []
    add = lambda level, msg: results.append((level, msg))
    path = os.path.join(os.path.expanduser(folder), "SKILL.md")
    if not os.path.exists(path):
        return [("FAIL", "no SKILL.md in this folder")]
    text = open(path, encoding="utf-8", errors="ignore").read()
    fm = front_matter(text)
    if fm is None:
        add("FAIL", "no front matter (the --- block with name and description at the top)")
        fm = {}
    name, desc = fm.get("name", ""), fm.get("description", "")
    folder_name = os.path.basename(os.path.normpath(os.path.expanduser(folder)))
    if not name:
        add("FAIL", "front matter has no name")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        add("FAIL", f"name '{name}' should be lowercase words joined by hyphens")
    elif name != folder_name:
        add("WARN", f"name '{name}' doesn't match the folder '{folder_name}'")
    if not desc:
        add("FAIL", "front matter has no description")
    else:
        if len(desc) < 120:
            add("WARN", f"description is short ({len(desc)} characters); say what it does and when to use it")
        if len(desc) > 1024:
            add("FAIL", f"description is {len(desc)} characters; the limit is 1024")
        if not re.search(r"(?i)\buse (it )?when\b", desc):
            add("WARN", "description has no 'Use when ...' part, so Claude may not know when to call it")
        if desc.count('"') < 2:
            add("WARN", "description has no quoted trigger phrases (the words the owner will actually say)")
    if "<" in text and re.search(r"<[a-z][a-z /'-]{2,40}>", text.split("---", 2)[-1]):
        left = sorted(set(re.findall(r"<([a-z][a-z /'-]{2,40})>", text)))[:5]
        add("FAIL", "template placeholders still in it: " + ", ".join(f"<{x}>" for x in left))
    if not re.search(r"(?i)brain(\.md)?", text):
        add("FAIL", "never mentions the brain file, so it won't know the business")
    if not re.search(r"(?im)^#+\s*done means", text):
        add("FAIL", "no 'Done means' section")
    if not re.search(r"(?im)^#+\s*never", text):
        add("FAIL", "no 'Never' section listing what it must not do")
    if not re.search(r"(?im)^\*\*specialty:\*\*\s*\S|^#+\s*specialty", text):
        add("FAIL", "no **Specialty:** line; every teammate owns one specialty")
    if not re.search(r"(?i)autonomy level|\blevel\s*[1-4]\b", text):
        add("WARN", "no autonomy level stated")
    lines = text.count("\n")
    if lines > 500:
        add("WARN", f"{lines} lines long; move detail into a references/ file")
    for pattern, label in SECRET_PATTERNS:
        if re.search(pattern, text):
            add("FAIL", f"contains {label}; remove it and keep secrets in the tool's own settings")
    if not results:
        add("PASS", "looks ready")
    return results


def main():
    folders = sys.argv[1:]
    if not folders:
        print(__doc__)
        sys.exit(2)
    failed = False
    for f in folders:
        print(f"{f}")
        for level, msg in check(f):
            print(f"  {level}  {msg}")
            failed = failed or level == "FAIL"
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
