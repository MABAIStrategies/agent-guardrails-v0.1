#!/usr/bin/env python3
import argparse, json, re, shlex

DESTRUCTIVE = [r'\brm\b', r'\bmv\b', r'\bchmod\b', r'\bchown\b', r'\bkill\b', r'\btruncate\b', r'>\s*[^ ]']
NETWORK = [r'\bcurl\b', r'\bwget\b', r'\bnpm\s+(install|publish)\b', r'\bpnpm\s+(add|install|publish)\b',
           r'\byarn\s+(add|install|publish)\b', r'\bpip\s+install\b', r'\bpoetry\s+add\b',
           r'\bgit\s+push\b', r'\bgh\s+pr\b', r'\bdeploy\b', r'\bkubectl\b', r'\bhelm\b']
PRIV = [r'\bsudo\b', r'\bdoas\b', r'\bsc.exe\b', r'\bsystemctl\b', r'\bservice\b']
WRITE = [r'\btee\b', r'\bsed\s+-i\b', r'\bperl\s+-pi\b', r'\btouch\b', r'\becho\b.*>']

def classify(cmd: str):
    flags = []
    def hit(group, patterns):
        matched = any(re.search(p, cmd) for p in patterns)
        if matched:
            flags.append(group)
        return matched

    if hit("privileged", PRIV):
        risk = "critical"
    elif hit("networked", NETWORK):
        risk = "high"
    elif hit("destructive", DESTRUCTIVE):
        risk = "high"
    elif hit("write_local", WRITE):
        risk = "medium"
    else:
        risk = "low"

    approval_required = risk in {"medium","high","critical"}
    return {"risk": risk, "flags": flags, "approval_required": approval_required}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--command", required=True)
    args = ap.parse_args()
    result = classify(args.command)
    result["command"] = args.command
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
