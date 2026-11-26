#!/usr/bin/env python3
"""Ledger for any pipeline sweep: remembers every find, skips repeats, writes the dated digest.

  sweep_ledger.py init   --dir DIR --title "Grant sweep" [--key org,title]
  sweep_ledger.py add    --dir DIR --file finds.json      # prints only the new ones
  sweep_ledger.py digest --dir DIR [--date YYYY-MM-DD]    # writes digests/DATE.md
  sweep_ledger.py status --dir DIR [--days 30]            # counts by stage, open finds
  sweep_ledger.py mark   --dir DIR --match TEXT --stage STAGE [--note TEXT]

finds.json is a list of objects. Required: the key fields (default org + title) and either
"url" or "drop_reason". Usual fields: score, why_fits, whats_thin, next_step. Any extra
fields (deadline, budget, location...) are kept and shown in the digest.
A find with "drop_reason" is logged and counted, never listed as a find.
Standard library only.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sys

BASE = ["key", "first_seen", "last_seen", "title", "org", "url", "score", "why_fits",
        "whats_thin", "next_step", "drop_reason", "stage", "stage_note"]
STAGES = ["new", "contacted", "applied", "won", "lost", "passed"]
DEFAULT_BANDS = [[8, "Act this week"], [6, "Worth a look"], [4, "Maybe"]]


def norm(s):
    s = re.sub(r"[^a-z0-9 ]+", " ", (s or "").lower())
    s = re.sub(r"\b(inc|llc|ltd|corp|co|the|a|an)\b", " ", s)
    return " ".join(s.split())


def load_cfg(d):
    p = os.path.join(d, "config.json")
    if not os.path.exists(p):
        sys.exit(f"No sweep at {d}. Run: sweep_ledger.py init --dir {d} --title \"...\"")
    return json.load(open(p, encoding="utf-8"))


def key_for(find, keys):
    parts = [norm(str(find.get(k, ""))) for k in keys]
    if not any(parts):
        return None
    return hashlib.sha1("|".join(parts).encode()).hexdigest()[:12]


def load_rows(d):
    p = os.path.join(d, "ledger.csv")
    if not os.path.exists(p):
        return {}, list(BASE)
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        fields = list(r.fieldnames or BASE)
        return {row["key"]: row for row in r if row.get("key")}, fields


def save_rows(d, rows, fields):
    with open(os.path.join(d, "ledger.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for row in sorted(rows.values(), key=lambda r: (r.get("first_seen", ""), r.get("org", ""))):
            w.writerow({k: row.get(k, "") for k in fields})


def score_of(row):
    try:
        return float(row.get("score") or 0)
    except ValueError:
        return 0.0


def band(score, bands):
    for floor, name in bands:
        if score >= floor:
            return name
    return None


def cmd_init(a):
    d = os.path.expanduser(a.dir)
    os.makedirs(os.path.join(d, "digests"), exist_ok=True)
    p = os.path.join(d, "config.json")
    if os.path.exists(p):
        print(f"Already set up: {p}")
        return
    cfg = {"title": a.title, "key": [k.strip() for k in a.key.split(",") if k.strip()], "bands": DEFAULT_BANDS}
    json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
    save_rows(d, {}, list(BASE))
    print(f"Sweep '{a.title}' set up in {d} (same find = same {', '.join(cfg['key'])})")


def cmd_add(a):
    d = os.path.expanduser(a.dir)
    cfg = load_cfg(d)
    finds = json.load(open(os.path.expanduser(a.file), encoding="utf-8"))
    if isinstance(finds, dict):
        finds = finds.get("finds", [finds])
    rows, fields = load_rows(d)
    today = dt.date.today().isoformat()
    new, seen, dropped, bad = [], 0, 0, []
    for f in finds:
        k = key_for(f, cfg["key"])
        if not k or not (f.get("url") or f.get("drop_reason")):
            bad.append(f.get("title") or str(f)[:60])
            continue
        for extra in f:
            if extra not in fields:
                fields.append(extra)
        if k in rows:
            rows[k]["last_seen"] = today
            seen += 1
            continue
        row = {kk: ("; ".join(map(str, v)) if isinstance(v, list) else str(v)) for kk, v in f.items()}
        row.update(key=k, first_seen=today, last_seen=today, stage=row.get("stage") or ("passed" if f.get("drop_reason") else "new"))
        rows[k] = row
        if f.get("drop_reason"):
            dropped += 1
        else:
            new.append(row)
    save_rows(d, rows, fields)
    print(f"{len(new)} new, {seen} already seen, {dropped} dropped by gates" + (f", {len(bad)} skipped (missing key fields or url)" if bad else ""))
    for r in sorted(new, key=score_of, reverse=True):
        print(f"  {score_of(r):>4.1f}  {r.get('title', '')} | {r.get('org', '')}")
    for b in bad:
        print(f"  skipped: {b}")


def cmd_digest(a):
    d = os.path.expanduser(a.dir)
    cfg = load_cfg(d)
    rows, fields = load_rows(d)
    day = a.date or dt.date.today().isoformat()
    todays = [r for r in rows.values() if r.get("first_seen") == day]
    kept = [r for r in todays if not r.get("drop_reason")]
    dropped = [r for r in todays if r.get("drop_reason")]
    bands = cfg.get("bands", DEFAULT_BANDS)
    shown = set(BASE)
    lines = [f"# {cfg['title']}: {day}", ""]
    listed = 0
    for floor, name in bands:
        group = [r for r in kept if band(score_of(r), bands) == name]
        if not group:
            continue
        lines += [f"## {name}", ""]
        for r in sorted(group, key=score_of, reverse=True):
            listed += 1
            head = f"**{r.get('title', '')}**" + (f", {r['org']}" if r.get("org") else "")
            lines.append(f"- {head} ({score_of(r):.1f}/10)  ")
            if r.get("url"):
                lines.append(f"  {r['url']}  ")
            extras = [f"{k}: {r[k]}" for k in fields if k not in shown and r.get(k)]
            if extras:
                lines.append(f"  {' · '.join(extras)}  ")
            for label, k in (("Why it fits", "why_fits"), ("What's thin", "whats_thin"), ("Next step", "next_step")):
                if r.get(k):
                    lines.append(f"  {label}: {r[k]}  ")
            lines.append("")
    low = len(kept) - listed
    if listed == 0:
        lines += ["Nothing new passed the filters today.", ""]
    foot = [f"{len(kept)} new finds"]
    if low:
        foot.append(f"{low} scored too low to list")
    if dropped:
        reasons = {}
        for r in dropped:
            reasons[r["drop_reason"]] = reasons.get(r["drop_reason"], 0) + 1
        foot.append(f"{len(dropped)} dropped by gates (" + ", ".join(f"{k}: {v}" for k, v in sorted(reasons.items())) + ")")
    lines += ["---", "; ".join(foot) + "."]
    out = os.path.join(d, "digests", f"{day}.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"Digest: {out} ({listed} listed)")


def cmd_status(a):
    d = os.path.expanduser(a.dir)
    cfg = load_cfg(d)
    rows, _ = load_rows(d)
    cutoff = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
    live = [r for r in rows.values() if not r.get("drop_reason")]
    counts = {s: sum(1 for r in live if r.get("stage") == s) for s in STAGES}
    print(f"{cfg['title']}: {len(live)} finds, {len(rows) - len(live)} dropped")
    print("  " + ", ".join(f"{s} {n}" for s, n in counts.items() if n))
    open_recent = sorted((r for r in live if r.get("stage") == "new" and r.get("first_seen", "") >= cutoff), key=score_of, reverse=True)
    if open_recent:
        print(f"Still open from the last {a.days} days:")
        for r in open_recent[:15]:
            print(f"  {score_of(r):>4.1f}  {r.get('first_seen')}  {r.get('title', '')} | {r.get('org', '')}")


def cmd_mark(a):
    d = os.path.expanduser(a.dir)
    load_cfg(d)
    if a.stage not in STAGES:
        sys.exit(f"Stage must be one of: {', '.join(STAGES)}")
    rows, fields = load_rows(d)
    m = norm(a.match)
    hits = [r for r in rows.values() if m and (m in norm(r.get("org")) or m in norm(r.get("title")))]
    if not hits:
        sys.exit(f"No find matches '{a.match}'")
    if len(hits) > 1 and not a.all:
        print("More than one match. Be more specific, or add --all:")
        for r in hits:
            print(f"  {r.get('title', '')} | {r.get('org', '')}")
        sys.exit(1)
    for r in hits:
        r["stage"] = a.stage
        if a.note:
            r["stage_note"] = a.note
        print(f"Marked {a.stage}: {r.get('title', '')} | {r.get('org', '')}")
    save_rows(d, rows, fields)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init"); p.add_argument("--dir", required=True); p.add_argument("--title", required=True); p.add_argument("--key", default="org,title")
    p = sub.add_parser("add"); p.add_argument("--dir", required=True); p.add_argument("--file", required=True)
    p = sub.add_parser("digest"); p.add_argument("--dir", required=True); p.add_argument("--date")
    p = sub.add_parser("status"); p.add_argument("--dir", required=True); p.add_argument("--days", type=int, default=30)
    p = sub.add_parser("mark"); p.add_argument("--dir", required=True); p.add_argument("--match", required=True)
    p.add_argument("--stage", required=True); p.add_argument("--note"); p.add_argument("--all", action="store_true")
    a = ap.parse_args()
    {"init": cmd_init, "add": cmd_add, "digest": cmd_digest, "status": cmd_status, "mark": cmd_mark}[a.cmd](a)


if __name__ == "__main__":
    main()
