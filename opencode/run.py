#!/usr/bin/env python3
"""Project-local OpenCode entry point; the upstream engine remains unchanged."""
import sys
from pathlib import Path

from x100 import cli, proof

def main():
    args = sys.argv[1:]
    root = Path.cwd().resolve()
    if not args or args[0] in ("help", "-h", "--help", "version", "--version"):
        return cli.main(args)
    if "--root" in args or args[0] == "hook":
        print("Run from the intended project root. Claude hooks are not supported here.", file=sys.stderr)
        return 2
    if Path(__file__).resolve().parent != root / ".opencode" / "x100-engine":
        print("Change into the project containing this installed toolkit first.", file=sys.stderr)
        return 2
    command = args[0]
    approved = "--approved-checks" in args
    if approved:
        args.remove("--approved-checks")
    if command == "check" and not approved:
        print("Inspect 'plan show' and obtain approval for its commands, then add --approved-checks.", file=sys.stderr)
        return 2
    state = proof.load_state(str(root))
    if command in ("check", "status", "done", "waive") and state:
        try:
            if state.get("plan_hash") != proof._plan_hash(proof.read_plan(str(root))):
                print("Plan changed since job start. Review the new plan and explicitly restart the job; old receipts cannot prove it.", file=sys.stderr)
                return 2
        except proof.ProofError as exc:
            print(exc, file=sys.stderr)
            return 2
    result = cli.main(args + ["--root", str(root)])
    if command == "plan" and args[1:2] == ["start"] and result == 0:
        print("OpenCode note: no automatic stop hook is installed. Run done explicitly.")
    return result

if __name__ == "__main__":
    sys.exit(main())
