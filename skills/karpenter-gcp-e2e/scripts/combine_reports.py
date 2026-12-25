#!/usr/bin/env python3
"""Combine an initial E2E report.md with focused rerun report(s) into one markdown results table.

Usage: python3 -I combine_reports.py INITIAL_REPORT [RERUN_REPORT ...] > table.md

A spec's result is the last non-skipped result across the given reports (rerun wins over initial).
Prints a per-suite table (Passed/Failed/Skipped/Run/Duration, durations from the initial run) with a
total row, then a `TOTALS passed failed skipped` line on stderr for headline use.
"""
import re, sys

SUITE = re.compile(r'<summary>(.*?) — \d+ passed.*?</summary>(.*?)</details></td>\s*<td>.*?</td><td>(.*?)</td>', re.S)
SPEC = re.compile(r'<li>(\S+) (pass|fail|skipped) · (.*?) \(([^)]*)\)</li>')

def parse(path):
    suites = {}
    for m in SUITE.finditer(open(path).read()):
        specs = {}
        for s in SPEC.finditer(m.group(2)):
            specs[s.group(3)] = "pass" if s.group(2) == "pass" else "fail" if s.group(2) == "fail" else "skipped"
        suites[m.group(1)] = (specs, m.group(3))
    return suites

def main(paths):
    initial = parse(paths[0])
    result = {n: dict(sp) for n, (sp, _) in initial.items()}
    reran = {n: 0 for n in initial}
    for p in paths[1:]:
        for n, (sp, _) in parse(p).items():
            for spec, st in sp.items():
                if st != "skipped" and n in result:
                    if result[n].get(spec) != st:
                        reran[n] += 1
                    result[n][spec] = st
    out = ["| Suite | Passed | Failed | Skipped | Run | Duration |", "|---|---:|---:|---:|---|---:|"]
    tot = [0, 0, 0]
    for n, (_, dur) in initial.items():
        c = [sum(1 for v in result[n].values() if v == k) for k in ("pass", "fail", "skipped")]
        tot = [a + b for a, b in zip(tot, c)]
        run = "initial" if not reran[n] else f"initial + rerun ({reran[n]} spec{'s' if reran[n] > 1 else ''})"
        out.append(f"| {n} | {c[0]} | {c[1]} | {c[2]} | {run} | {dur} |")
    out.append(f"| **Total** | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | | |")
    print("\n".join(out))
    print(f"TOTALS {tot[0]} {tot[1]} {tot[2]}", file=sys.stderr)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
