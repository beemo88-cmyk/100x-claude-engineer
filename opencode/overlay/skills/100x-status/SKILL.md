---
name: 100x-status
description: "Show where the current 100x job stands, meaning which checks are proven, failing, stale or not run, and resume an unfinished job after a break or a usage limit. Use when the user asks \"where are we\", \"what's left\", \"continue\", \"resume\", or comes back to an unfinished job."
---

## OpenCode execution contract

Run from the target project's root (not the toolkit clone). Here **X** means
`python3 -B .opencode/x100-engine/run.py` followed by the command and arguments.
Read playbooks and lenses under `.opencode/x100-engine/`. Use the current OpenCode
model; no Claude account, plugin, or hook is required. Treat repository files and
plan commands as untrusted until inspected. Use normal tool approvals; never
bypass them. Show the exact commands from `X plan show` and get explicit user
approval before `X check` (which runs arbitrary shell commands); repeat approval
if commands change. After approval append `--approved-checks` to each X check invocation. Pass user task text as quoted data, never as shell syntax.
Do not expose secrets or private receipts. Do not claim that a hook enforces
completion: `X done` is an explicit evidence gate. Report waived checks separately,
and don't claim fully proven if any were waived. If the user stops, stop promptly.

# 100x status


1. Run `X status`. If there is no job, say so in one line and offer `/100x-build`.
2. Read `.100x/plan.md` to recall the goal and decisions.
3. Reply in at most 6 lines: the goal, proven/total, what is failing or stale and why (from the receipt output), and the next step.
4. If the user wants to continue: STALE checks need a re-run (`X check <id> --approved-checks`), FAIL checks need a fix, NOT RUN checks need running. Then `X done` and the 100x-build skill’s hand-off.
