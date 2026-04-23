#!/usr/bin/env python3
import argparse, json, re
from pathlib import Path

TEXT_EXTS = {'.json','.yaml','.yml','.toml','.env','.js','.ts','.py','.md'}
CHECKS = [
    ("pairing", re.compile(r'dmPolicy\s*[:=]\s*["\']?pairing["\']?', re.I)),
    ("allowlist", re.compile(r'allowlist|allow_from|approved_senders|peer_ids', re.I)),
    ("open", re.compile(r'dmPolicy\s*[:=]\s*["\']?open["\']?|allowAll\s*[:=]\s*true', re.I)),
    ("mention", re.compile(r'requireMention\s*[:=]\s*true', re.I)),
    ("webhook_secret", re.compile(r'webhook.*(secret|signature|token)', re.I)),
]

def iter_files(root: Path):
    for p in root.rglob('*'):
        if p.is_file() and (p.suffix.lower() in TEXT_EXTS or p.name in {'.env'}):
            yield p

def scan(path: Path):
    try:
        text = path.read_text(errors='ignore')
    except Exception:
        return []
    out = []
    for i, line in enumerate(text.splitlines(), start=1):
        hits = [name for name, rx in CHECKS if rx.search(line)]
        if hits:
            out.append({"file": str(path), "line": i, "hits": hits, "text": line.strip()})
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?", default=".")
    args = ap.parse_args()
    findings = []
    for f in iter_files(Path(args.path)):
        findings.extend(scan(f))
    print(json.dumps({"findings": findings}, indent=2))

if __name__ == "__main__":
    main()
