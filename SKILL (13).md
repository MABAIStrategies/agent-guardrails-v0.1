#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", help="Path to query JSON")
    ap.add_argument("--require", nargs="+", required=True, help="Required scope keys")
    ap.add_argument("--set", nargs="*", default=[], help="key=value pairs to merge into where filter")
    args = ap.parse_args()

    query = {}
    if args.input:
        query = json.loads(Path(args.input).read_text())

    where = dict(query.get("where") or query.get("filter") or {})
    for pair in args.set:
        key, value = pair.split("=", 1)
        where[key] = value

    missing = [k for k in args.require if not where.get(k)]
    ok = not missing

    output = dict(query)
    output["where"] = where

    print(json.dumps({
        "ok": ok,
        "missing": missing,
        "query": output
    }, indent=2))

    if not ok:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
