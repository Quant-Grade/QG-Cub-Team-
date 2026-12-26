"""Quant-Grade / Cub Team | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path
from hashlib import sha256


def fingerprint(value):
    return sha256(value.encode()).hexdigest()


def evaluate(worker, reviewer, leader, brief, submitted, reviewed, current, approved):
    people = {worker, reviewer, leader}
    separate = len(people) == 3 and all(p.strip() != "" for p in people)
    reference = fingerprint(submitted)
    rows = [
        ("Task version", str(brief), brief == 4),
        ("Distinct people", f"{len(people)} / 3", separate),
        ("Review matches", fingerprint(reviewed)[:12], fingerprint(reviewed) == reference),
        ("Current artifact", fingerprint(current)[:12], fingerprint(current) == reference),
        ("Reviewer verdict", "Approved" if approved else "Returned", approved),
    ]
    for row, stop in zip(rows, ["Refresh brief", "Separate duties", "Wrong review", "Review again", "Returned"]):
        if not row[2]:
            return stop, rows
    return "Ready for lead", rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
