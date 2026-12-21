---
name: 100x-unslop
description: "Find and remove AI slop from code, UI and text, meaning the generic patterns that make work look machine-made and unreviewed (purple gradients, emoji icons, fake metrics, filler comments, over-abstracted code, hype copy). Use when the user says something looks AI-made, generic or vibe-coded, asks to clean up or polish generated work, or before shipping a landing page, README or UI."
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

# 100x unslop

Scope: use the current request

1. Read `.opencode/x100-engine/unslop.md`.
2. Use `.100x/map.md` (run `python3 -B .opencode/x100-engine/run.py map` if missing) to find the UI, copy and docs files in scope.
3. List what you find in three groups: **UI**, **code**, **words**. Each item: file and line, the tell, the replacement.
4. Respect choices the user made on purpose. A brand colour or a font they chose is not slop, even if it is on the list.
5. Ask once whether to apply the fixes, then apply them in small commits' worth of changes and run the project's checks after.
