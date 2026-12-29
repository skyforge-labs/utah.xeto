"""Read-only screening of DFCM Appendix F against compiled concrete points."""
import argparse
from collections import Counter, defaultdict
import hashlib
from pathlib import Path
import re

import openpyxl


def compare(row, point):
    _, nav, short, kind, unit, mode, interval, tags = point
    _, name, markers, dtype, uom, history = (str(v or "").strip() for v in row[:6])
    issues = []
    if nav != name:
        issues.append("legacy name")
    expected = {"Num": "Number", "Bool": "Bool", "enum": "Str"}[dtype.split(",")[0]]
    if kind != expected:
        issues.append("kind")
    if expected == "Number" and uom and {"F": "°F", "MMbtu": "MMBTU"}.get(uom, uom) != unit:
        issues.append("unit")
    required = {m.strip() for m in markers.split(",") if m.strip()}
    if "hisMode:cov" in required and mode == "cov":
        required.remove("hisMode:cov")
    missing = required - set(tags.split(","))
    if missing:
        issues.append("tags " + " ".join(sorted(missing)))
    policy = history.lower().replace(" ", "").split(",")
    if policy[0] == "int":
        if mode not in ("sampled", "consumption"):
            issues.append("history mode")
    elif policy[0] != "cov" or mode != "cov":
        issues.append("history mode")
    if len(policy) > 1 and interval != ("24hr" if policy[1] == "24" else policy[1]):
        issues.append("interval")
    return issues


def audit(workbook, inventory):
    if hashlib.sha256(workbook.read_bytes()).hexdigest() != "798386634e3c82e4913eb7e48ce711a8e164e0174b2c914289e140b2950133cc":
        raise ValueError("Unrecognized Appendix F revision. Review column layout before comparing.")
    index = defaultdict(list)
    for line in inventory.read_text(encoding="utf-8").splitlines():
        point = line.split("\t")
        for name in set(point[1:3]) - {""}:
            index[name].append(point)
    counts = Counter()
    book = openpyxl.load_workbook(workbook, read_only=True, data_only=True)
    print("sheet\trow\tstatus\tcandidate checks")
    for sheet in book.worksheets[3:]:
        for n, row in enumerate(sheet.values, 1):
            if not re.match(r"^(Num,|Bool$|enum$)", str(row[3])):
                continue
            matches = index[str(row[1] or "").strip()]
            results = [(p[0], compare(row, p)) for p in matches]
            status = ("unmapped" if not results else "ambiguous" if len(results) > 1
                      else "review" if results[0][1] else "candidate")
            counts[status] += 1
            details = " | ".join(q + " " + ", ".join(errors) for q, errors in results)
            print(sheet.title, n, status, details.replace("\n", " "), sep="\t")
    book.close()
    print("Total", sum(counts.values()), dict(counts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    audit(args.workbook, args.inventory)
