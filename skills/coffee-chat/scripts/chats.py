#!/usr/bin/env python3
"""A small local log of networking chats. Standard library only, no network.

chats.py add NAME [--role R] [--via WHO] [--met YYYY-MM-DD]
chats.py next NAME YYYY-MM-DD "what to do"
chats.py done NAME          clear the next step
chats.py due [--on YYYY-MM-DD]
chats.py tree               who led to whom
chats.py remove NAME        delete a person

File: ~/.coffee-chat/chats.csv, or --file, or COFFEE_CHAT_FILE.
"""
import argparse
import csv
import datetime as dt
import os
import sys
import tempfile

FIELDS = ["name", "role", "via", "met", "next_date", "next_step"]


def day(text):
    try:
        return dt.date.fromisoformat(text).isoformat()
    except ValueError:
        raise argparse.ArgumentTypeError("use YYYY-MM-DD, got %r" % text)


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: (r.get(k) or "") for k in FIELDS} for r in csv.DictReader(f)]


def save(path, rows):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, mode=0o700, exist_ok=True)
    # write beside the file and swap, so a crash never leaves half a log; mkstemp makes it private to the user
    fd, tmp = tempfile.mkstemp(dir=folder, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, FIELDS)
            w.writeheader()
            w.writerows(rows)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def key(name):
    return " ".join(name.split()).casefold()


def find(rows, name):
    for r in rows:
        if key(r["name"]) == key(name):
            return r
    sys.exit("No one called %r in the log." % name)


def tree(rows):
    lines, known, shown = [], {key(r["name"]) for r in rows}, set()

    def walk(row, depth, note=""):
        if key(row["name"]) in shown:
            return
        shown.add(key(row["name"]))
        lines.append("  " * depth + row["name"] + (", " + row["role"] if row["role"] else "") + note)
        for r in rows:
            if r["via"] and key(r["via"]) == key(row["name"]):
                walk(r, depth + 1)

    for r in rows:
        if not r["via"] or key(r["via"]) not in known:
            walk(r, 0, " (via %s)" % r["via"] if r["via"] else "")
    for r in rows:  # people who introduced each other in a circle
        walk(r, 0)
    return lines


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--file", default=os.environ.get("COFFEE_CHAT_FILE") or os.path.expanduser("~/.coffee-chat/chats.csv"))
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("add")
    a.add_argument("name")
    a.add_argument("--role", default="")
    a.add_argument("--via", default="")
    a.add_argument("--met", type=day)
    n = s.add_parser("next")
    n.add_argument("name")
    n.add_argument("date", type=day)
    n.add_argument("step")
    for c in ("done", "remove"):
        s.add_parser(c).add_argument("name")
    d = s.add_parser("due")
    d.add_argument("--on", type=day, default=dt.date.today().isoformat())
    s.add_parser("tree")
    o = p.parse_args(argv)
    rows = load(o.file)

    if o.cmd == "add":
        if not o.name.strip():
            p.error("the name is empty")
        row = next((r for r in rows if key(r["name"]) == key(o.name)), None)
        if row:  # a second add fills in or updates, never duplicates
            row.update({k: v for k, v in (("role", o.role), ("via", o.via), ("met", o.met)) if v})
        else:
            rows.append(dict(dict.fromkeys(FIELDS, ""), name=" ".join(o.name.split()), role=o.role, via=o.via, met=o.met or ""))
        save(o.file, rows)
        print("Updated." if row else "Added.")
    elif o.cmd == "next":
        find(rows, o.name).update(next_date=o.date, next_step=o.step)
        save(o.file, rows)
        print("Set for %s." % o.date)
    elif o.cmd == "done":
        find(rows, o.name).update(next_date="", next_step="")
        save(o.file, rows)
        print("Cleared.")
    elif o.cmd == "remove":
        rows.remove(find(rows, o.name))
        for r in rows:
            if key(r["via"]) == key(o.name):
                r["via"] = ""
        save(o.file, rows)
        print("Removed.")
    elif o.cmd == "due":
        hits = sorted((r for r in rows if r["next_date"] and r["next_date"] <= o.on), key=lambda r: r["next_date"])
        for r in hits:
            print("%s  %s: %s%s" % (r["next_date"], r["name"], r["next_step"], "  LATE" if r["next_date"] < o.on else ""))
        if not hits:
            print("Nothing due.")
    elif o.cmd == "tree":
        print("\n".join(tree(rows)) or "The log is empty.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
