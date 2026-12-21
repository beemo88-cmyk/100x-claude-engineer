---
name: 100x-plan
description: "Write a senior-level plan for a software task without changing any code. Use when the user wants to see the approach, the decisions, the risks and the files before anything is built (\"plan this\", \"how would you build X\", \"what would it take to add Y\"). Produces a one-screen plan with defaults the user can override and the checks that will prove it."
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

# 100x plan


Task to plan: use the current user request.

1. Know the project: read `.100x/map.md` (run `X map` first if it is missing or stale), then `X find <words from the task>`. Open only the files that come back and matter.
2. Size the job (tiny, small, medium, large) using the table in `.opencode/skills/100x-build/SKILL.md`. For tiny and small tasks, say so and give a three-line plan; don't inflate it.
3. For medium and large tasks, read the matching playbook in `.opencode/x100-engine/playbooks/` and only the lenses the task touches in `.opencode/x100-engine/lenses/`.
4. Write `.100x/plan.md` from `.opencode/x100-engine/templates/plan.md` and show it in chat. One screen. Decisions get a default and a one-line reason. Checks are real commands.
5. Ask at most one question, with your default in it. Change no code. Do not start a job.

When the user says go, continue with the 100x-build skill from step 3.6 (`X plan start`).
