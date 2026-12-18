"""Write only the cited BibTeX entries (from main.aux) to refs_to_check.tmp for the reference checker."""
import re
from pathlib import Path

aux = Path("main.aux").read_text(encoding="utf-8")
keys = set()
for m in re.finditer(r"\\citation\{([^}]*)\}", aux):
    keys.update(k.strip() for k in m.group(1).split(","))
bib = Path("references.bib").read_text(encoding="utf-8")
entries = re.split(r"(?m)^(?=@)", bib)
keep = [e for e in entries if (m := re.match(r"@\w+\{([^,]+),", e)) and m.group(1).strip() in keys]
Path("refs_to_check.tmp").write_text("\n".join(keep), encoding="utf-8")
print(f"{len(keys)} cited keys, {len(keep)} entries written")
