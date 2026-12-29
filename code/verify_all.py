"""Run from a clean, flat extraction with python -B -S verify_all.py."""
from pathlib import Path
import ast
import hashlib
import os
import re
import subprocess
import sys

def ensure(condition, message):
    if not condition:
        raise SystemExit(message)

def integrity():
    listing = Path("SHA256SUMS.txt")
    ensure(listing.is_file() and not listing.is_symlink(), "manifest unavailable")
    covered = set()
    for line in listing.read_text(encoding="ascii").splitlines():
        found = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_][A-Za-z0-9_.-]*)", line)
        ensure(found, "malformed SHA-256 row")
        digest, name = found.groups()
        file = Path(name)
        ensure(name not in covered and file != listing, "duplicate or self reference")
        ensure(file.is_file() and not file.is_symlink(), "missing or nonregular: "+name)
        ensure(hashlib.sha256(file.read_bytes()).hexdigest() == digest, "digest mismatch: "+name)
        covered.add(name)
    ensure(covered == {p.name for p in Path.cwd().iterdir() if p.name != listing.name}, "coverage error")
    print("SHA-256 passed |", len(covered), "payload files | full coverage", flush=True)

def audit():
    lengths = []
    for p in Path.cwd().glob("*.py"):
        source = p.read_text(encoding="utf8")
        lengths.append(len(source.splitlines()))
        ensure(lengths[-1] <= 120, "module too long: "+p.name)
        for node in ast.walk(ast.parse(source)):
            ensure(not isinstance(node, ast.Assert), "assert gate")
            if isinstance(node, ast.Constant):
                ensure(type(node.value).__name__ not in ("float","complex"), "inexact literal")
            if isinstance(node, ast.Name):
                ensure(node.id not in {"float","eval","exec","complex"}, "forbidden name")
    print("source checks passed |",len(lengths),"modules | max lines",max(lengths),flush=True)

def main():
    os.chdir(Path(__file__).resolve().parent)
    ensure(sys.version_info >= (3,10), "Python 3.10 or later required")
    integrity()
    audit()
    for name in ("verify.py","checks_recount.py","negative_controls.py"):
        subprocess.run([sys.executable,"-B","-S",name],check=True)
    print("PASS | all checks complete")

if __name__ == "__main__":
    main()
