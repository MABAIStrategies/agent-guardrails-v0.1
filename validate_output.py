#!/usr/bin/env python3
import argparse, re, sys
from pathlib import Path

RX = re.compile(r'<final>\s*(.*?)\s*</final>', re.S | re.I)

def extract(path: Path):
    text = path.read_text()
    m = RX.search(text)
    if not m:
        raise SystemExit("No <final>...</final> block found.")
    print(m.group(1).strip())

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    ex = sub.add_parser("extract")
    ex.add_argument("file")
    args = ap.parse_args()
    if args.cmd == "extract":
        extract(Path(args.file))

if __name__ == "__main__":
    main()
