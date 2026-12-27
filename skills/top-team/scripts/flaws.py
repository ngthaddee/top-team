#!/usr/bin/env python3
"""Flaw ledger for the top-team skill. Standard library only.

It keeps every flaw in team/flaws.json and decides whether the work is done.
Only the head of project runs it, one command at a time.
"""
import argparse
import json
import os
import sys

SEVERITIES = ["blocker", "major", "minor", "polish"]
ROLES = ["analyzer", "enemy"]


def stop(message):
    print("ERROR: " + message, file=sys.stderr)
    sys.exit(2)


def load(path):
    if not os.path.exists(path):
        stop(f"{path} not found. Run 'init' first, from the project folder.")
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except ValueError as e:
        stop(f"{path} is not readable JSON ({e}). Repair it before going on.")


def save(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    temp = path + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(temp, path)


def find(data, flaw_id):
    for flaw in data["flaws"]:
        if flaw["id"].lower() == flaw_id.lower():
            return flaw
    stop(f"no flaw called {flaw_id}")


def same(a, b):
    return a.strip().lower() == b.strip().lower()


def note(data, flaw, event, by, text):
    flaw["history"].append({"round": data["round"], "event": event, "by": by, "note": text})


def cmd_init(a):
    if os.path.exists(a.file):
        stop(f"{a.file} already exists. Carry on with it, or move it away first.")
    save(a.file, {"round": 1, "looks": [], "flaws": []})
    print(f"Ledger created: {a.file}. Round 1.")


def cmd_add(a):
    data = load(a.file)
    cause = find(data, a.caused_by)["id"] if a.caused_by else None
    flaw = {
        "id": f"F-{len(data['flaws']) + 1:02d}",
        "title": a.title,
        "severity": a.severity,
        "where": a.where,
        "evidence": a.evidence,
        "found_by": a.by,
        "found_in_round": data["round"],
        "caused_by": cause,
        "status": "open",
        "fixers": [],
        "failed_checks": 0,
        "history": [],
    }
    note(data, flaw, "found", a.by, a.evidence)
    data["flaws"].append(flaw)
    save(a.file, data)
    print(f"{flaw['id']} added ({a.severity}).")


def each(a, change):
    """Apply one change to every flaw named. If one is refused, nothing is saved."""
    data = load(a.file)
    messages = [change(data, find(data, flaw_id)) for flaw_id in a.id]
    save(a.file, data)
    print("\n".join(messages))


def cmd_fixed(a):
    def change(data, flaw):
        if flaw["status"] != "open":
            stop(f"{flaw['id']} is {flaw['status']}, not open")
        flaw["status"] = "fixed"
        if not any(same(a.by, x) for x in flaw["fixers"]):
            flaw["fixers"].append(a.by)
        note(data, flaw, "fixed", a.by, a.note)
        return f"{flaw['id']} marked fixed. It still needs a check by someone else, in a new round."
    each(a, change)


def cmd_check(a):
    def change(data, flaw):
        if flaw["status"] != "fixed":
            stop(f"{flaw['id']} is {flaw['status']}. Only a fixed flaw can be checked.")
        if any(same(a.by, x) for x in flaw["fixers"]):
            stop(f"{a.by} worked on the repair of {flaw['id']} and cannot check it")
        last_fix = max(h["round"] for h in flaw["history"] if h["event"] == "fixed")
        if last_fix == data["round"]:
            stop("start a new round before checking repairs, so that fresh eyes do it")
        note(data, flaw, "check " + a.result, a.by, a.note)
        if a.result == "pass":
            flaw["status"] = "closed"
            return f"{flaw['id']} closed."
        flaw["status"] = "open"
        flaw["failed_checks"] += 1
        message = f"{flaw['id']} open again."
        if flaw["failed_checks"] >= 2:
            message += " RETHINK: the repair has failed twice, so the plan is probably wrong here."
        return message
    each(a, change)


def cmd_reopen(a):
    data = load(a.file)
    flaw = find(data, a.id)
    if flaw["status"] not in ("closed", "accepted", "dropped"):
        stop(f"{flaw['id']} is already {flaw['status']}")
    flaw["status"] = "open"
    note(data, flaw, "reopened", a.by, a.note)
    save(a.file, data)
    print(f"{flaw['id']} open again.")


def cmd_drop(a):
    data = load(a.file)
    flaw = find(data, a.id)
    if flaw["status"] in ("closed", "dropped"):
        stop(f"{flaw['id']} is already {flaw['status']}")
    if any(same(a.by, x) for x in flaw["fixers"]):
        stop(f"{a.by} worked on the repair of {flaw['id']} and cannot drop it")
    flaw["status"] = "dropped"
    note(data, flaw, "dropped", a.by, a.reason)
    save(a.file, data)
    print(f"{flaw['id']} dropped. The gate will show it with its reason.")


def cmd_severity(a):
    data = load(a.file)
    flaw = find(data, a.id)
    old = flaw["severity"]
    if old == a.to:
        stop(f"{flaw['id']} is already {old}")
    flaw["severity"] = a.to
    note(data, flaw, f"severity {old} -> {a.to}", a.by, a.reason)
    save(a.file, data)
    print(f"{flaw['id']}: {old} -> {a.to}. The gate will show the change.")


def cmd_accept(a):
    if not a.user_agreed:
        stop("only the user can accept a flaw. Ask them, then add --user-agreed")

    def change(data, flaw):
        if flaw["status"] not in ("open", "fixed"):
            stop(f"{flaw['id']} is already {flaw['status']}")
        flaw["status"] = "accepted"
        note(data, flaw, "accepted", "user", a.reason)
        return f"{flaw['id']} accepted by the user. Keep it in the final report."
    each(a, change)


def cmd_looked(a):
    data = load(a.file)
    if any(same(a.by, x) for flaw in data["flaws"] for x in flaw["fixers"]):
        stop(f"{a.by} repaired part of this work and cannot be its {a.role}")
    if any(same(a.by, x["by"]) and x["role"] != a.role for x in data["looks"]):
        stop(f"{a.by} already had the other role. Analyzer and enemy must be different agents.")
    data["looks"].append({"round": data["round"], "role": a.role, "by": a.by, "covered": a.covered})
    save(a.file, data)
    print(f"Round {data['round']}: examination by {a.by} ({a.role}) recorded.")


def cmd_round(a):
    data = load(a.file)
    data["round"] += 1
    save(a.file, data)
    print(f"Round {data['round']} started.")
    if data["round"] > 3:
        print("ASK THE USER first, unless they already agreed to go on.")


def reasons_not_clean(data):
    # A repair can only be checked in a later round, so a flaw found now keeps
    # the gate shut now, unless the user accepts it or it is dropped.
    now = data["round"]
    out = []
    for flaw in data["flaws"]:
        if flaw["severity"] == "polish":
            continue
        # accepted and dropped flaws are settled; the gate still lists them
        if flaw["status"] == "open":
            cause = f" [caused by the repair of {flaw['caused_by']}]" if flaw.get("caused_by") else ""
            out.append(f"{flaw['id']} is open ({flaw['severity']}): {flaw['title']}{cause}")
        elif flaw["status"] == "fixed":
            out.append(f"{flaw['id']} is fixed but not checked: {flaw['title']}")
    for role in ROLES:
        if not any(x["round"] == now and x["role"] == role for x in data["looks"]):
            out.append(f"no examination by an {role} in round {now}")
    return out


def cmd_gate(a):
    data = load(a.file)
    reasons = reasons_not_clean(data)
    if reasons:
        print(f"NOT CLEAN (round {data['round']})")
        for r in reasons:
            print("- " + r)
        # Not while an examination is still missing: the round is not over yet.
        if data["round"] >= 3 and not any(r.startswith("no examination") for r in reasons):
            print("ASK THE USER before repairing anything, unless they said 'until clean': accept what is open, one more round, or cut scope.")
        sys.exit(1)
    print(f"CLEAN (round {data['round']})")
    for x in data["looks"]:
        if x["round"] == data["round"]:
            print(f"- examined by {x['by']} ({x['role']}): {x.get('covered', 'not recorded')}")
    for flaw in data["flaws"]:
        name = f"{flaw['id']} {flaw['title']}"
        if flaw["status"] == "accepted":
            print(f"- accepted by the user: {name}")
        elif flaw["status"] == "dropped":
            print(f"- dropped: {name} ({flaw['history'][-1]['note']})")
        elif flaw["severity"] == "polish" and flaw["status"] != "closed":
            print(f"- polish left: {name}")
        for h in flaw["history"]:
            if h["event"].startswith("severity "):
                print(f"- {h['event']}: {name} ({h['note']})")


def cmd_list(a):
    data = load(a.file)

    def cell(text):
        return str(text).replace("|", "\\|").replace("\n", " ")

    print(f"Round {data['round']}\n")
    print("| Flaw | Severity | Status | Found by | Round | Where | Title |")
    print("|---|---|---|---|---|---|---|")
    for f in sorted(data["flaws"], key=lambda f: SEVERITIES.index(f["severity"])):
        if a.open and f["status"] in ("closed", "accepted", "dropped"):
            continue
        row = [f["id"], f["severity"], f["status"], f["found_by"], f["found_in_round"], f["where"], f["title"]]
        print("| " + " | ".join(cell(x) for x in row) + " |")


def build_parser():
    p = argparse.ArgumentParser(description="Flaw ledger for the top-team skill.")
    p.add_argument("--file", default=os.path.join("team", "flaws.json"), help="ledger path (default: team/flaws.json)")
    s = p.add_subparsers(dest="command", required=True)

    s.add_parser("init", help="create the ledger").set_defaults(run=cmd_init)

    c = s.add_parser("add", help="record a confirmed flaw")
    c.add_argument("--title", required=True)
    c.add_argument("--severity", required=True, choices=SEVERITIES)
    c.add_argument("--where", required=True)
    c.add_argument("--evidence", required=True, help="how to reproduce it")
    c.add_argument("--by", required=True, help="who found it")
    c.add_argument("--caused-by", metavar="F-NN", help="the flaw whose repair caused this one")
    c.set_defaults(run=cmd_add)

    c = s.add_parser("fixed", help="a fixer says it is repaired")
    c.add_argument("id", nargs="+")
    c.add_argument("--by", required=True)
    c.add_argument("--note", required=True)
    c.set_defaults(run=cmd_fixed)

    c = s.add_parser("check", help="someone else checks the repair")
    c.add_argument("id", nargs="+")
    c.add_argument("--by", required=True)
    c.add_argument("--result", required=True, choices=["pass", "fail"])
    c.add_argument("--note", required=True)
    c.set_defaults(run=cmd_check)

    c = s.add_parser("reopen", help="a closed flaw came back")
    c.add_argument("id")
    c.add_argument("--by", required=True)
    c.add_argument("--note", required=True)
    c.set_defaults(run=cmd_reopen)

    c = s.add_parser("drop", help="it was a duplicate or not a flaw after all")
    c.add_argument("id")
    c.add_argument("--by", required=True)
    c.add_argument("--reason", required=True)
    c.set_defaults(run=cmd_drop)

    c = s.add_parser("severity", help="correct a severity, with a reason")
    c.add_argument("id")
    c.add_argument("--to", required=True, choices=SEVERITIES)
    c.add_argument("--by", required=True)
    c.add_argument("--reason", required=True)
    c.set_defaults(run=cmd_severity)

    c = s.add_parser("accept", help="the user chooses to live with it")
    c.add_argument("id", nargs="+")
    c.add_argument("--reason", required=True)
    c.add_argument("--user-agreed", action="store_true")
    c.set_defaults(run=cmd_accept)

    c = s.add_parser("looked", help="an analyzer or enemy finished examining the work in this round")
    c.add_argument("--role", required=True, choices=ROLES)
    c.add_argument("--by", required=True)
    c.add_argument("--covered", required=True, help="what was really examined, and what was not")
    c.set_defaults(run=cmd_looked)

    s.add_parser("round", help="start the next round").set_defaults(run=cmd_round)
    s.add_parser("gate", help="is the work done? exit code 0 means CLEAN").set_defaults(run=cmd_gate)

    c = s.add_parser("list", help="print the ledger as a table")
    c.add_argument("--open", action="store_true", help="only what is not settled")
    c.set_defaults(run=cmd_list)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    main()
