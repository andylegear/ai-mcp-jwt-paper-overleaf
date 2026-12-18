"""QC: every macro used in the sections is generated, and list hard-coded numbers in the prose for manual review."""
import re
from pathlib import Path

gen = Path("generated/numbers.tex").read_text(encoding="utf-8")
defined = set(re.findall(r"\\defnum\{\\(\w+)\}", gen))
own = {"DFR", "RQ", "eg", "ie", "archiveDOI", "anon"}
used, hard = set(), []
for f in sorted(Path("sections").glob("*.tex")) + sorted(Path("figures").glob("*.tex")):
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("%"):
            continue
        for m in re.findall(r"\\([a-z][A-Za-z]+)", line):
            if m in defined:
                used.add(m)
        prose = re.sub(r"\\(cite|ref|label|input|includegraphics|begin|end)\{[^}]*\}|\\[A-Za-z]+|\[[^\]]*\]", " ", line)
        for n in re.findall(r"(?<![\w.])\d[\d,.{}]*\s?%?", prose):
            hard.append(f"{f.name}:{i}: {n.strip()}")
missing = [m for f in Path("sections").glob("*.tex") for m in re.findall(r"\\((?:n|dfr|ci|mh|eco|eThree|lOne|tier|lev|seg|temp|rate|noRelay|fail|kw|gee|period|mcp|lon|handle|bits|tost|ctx|trunc)[A-Z]\w*)", f.read_text(encoding="utf-8")) if m not in defined]
print("macros used:", len(used), "| undefined number-like macros:", sorted(set(missing)) or "none")
print("hard-coded numbers in prose:")
print("\n".join(hard))
