# 100x Engineer for OpenCode

An additive, project-scoped adapter for the MIT-licensed 100x Claude Engineer 0.1.1
by Venus (@RitOnchain). The upstream Python engine, 12 specialist lenses and 10
playbooks are reused; the existing Claude plugin stays unchanged.

## Start here (Ubuntu / Linux)

Prerequisites: Python 3.9+, OpenCode, and an OpenCode model provider you can access.
No Claude subscription is required. Provider usage charges may still apply.

If using the GitHub repository:

```bash
git clone https://github.com/beemo88-cmyk/100x-claude-engineer.git
cd 100x-claude-engineer
```

If using the standalone ZIP, unzip it, then enter its `100x-opencode` directory
instead of cloning. From either toolkit directory:

```bash
mkdir -p "$HOME/100x-practice"
python3 -B opencode/install.py install --project "$HOME/100x-practice"
cd "$HOME/100x-practice"
python3 -B .opencode/x100-engine/run.py help
opencode
```

Use your existing OpenCode installation and model configuration. If OpenCode is
not installed, follow https://opencode.ai/docs/. Restart OpenCode after installation.
Run from the target project root, not a nested directory or toolkit checkout.

Select the **100x-engineer** primary agent or use one of the commands in the table.
The reviewer is a read-only subagent, not a separate model subscription.

| OpenCode command | What to expect |
|---|---|
| /100x-map | Map and index the current project's stack, files and likely commands |
| /100x-plan add a notes CLI | Plan, choices, risks and executable checks without implementing code |
| /100x-build add a notes CLI | Route by task size, implement, test and report |
| /100x-fix saving fails | Reproduce, identify the cause, and verify the fix |
| /100x-review | Evidence-based review, without editing application code |
| /100x-unslop | Identify generic/distracting UI, code and copy; ask before edits |
| /100x-status | See the job and open checks; resume on request |

## How this works

```
User task -> map -> size task -> relevant lenses/playbook
          -> plan and approval -> implementation -> checks -> report
```

Tiny changes use the nearest test instead of a large plan. Sensitive work
(auth, money, personal data, permission changes, deletion) gets a full plan.
The primary agent chooses relevant references instead of launching twelve agents.
The reviewer can be requested for independent context when supported.

Installed structure:

```
.opencode/
  agents/                 two agent profiles
  commands/               seven /100x-* commands
  skills/                 seven on-demand workflows
  x100-engine/            original Python engine, lenses, playbooks, wrapper
.100x/                    generated map, plan, receipts and report
```

The installer does not change opencode.json, existing agents or global settings.
It refuses collisions, supports idempotent reinstall, and records original file hashes.

## CLI cheatsheet

Run from the target project's root. X below is shorthand for
`python3 -B .opencode/x100-engine/run.py`.

| CLI | Purpose |
|---|---|
| X map | Refresh project map |
| X find login | Locate relevant code |
| X plan show | Inspect the exact commands in the plan |
| X plan start "goal" | Start proof job after review |
| X check C1 --approved-checks | Run approved C1 and record receipt |
| X check all --approved-checks | Run all approved checks |
| X status | Show PASS, FAIL, STALE, NOT RUN, WAIVED |
| X done | Generate report; nonzero exit while checks remain open |
| X close "user cancelled" | Close an abandoned job |

**Approval matters:** the upstream proof engine executes plan commands through
a shell. The wrapper requires an explicit flag for check execution; this is
an acknowledgement, not a security sandbox. Read commands before approving.
Never paste credentials into prompts or plans. Receipts can contain test output;
review before sharing. Consider ignoring `.100x/` in your own Git configuration.
Do not use production data for planted failures.

## Learning exercise

1. Start with /100x-map in a clean Python practice project.
2. Ask /100x-plan build a Python CLI that stores study notes in JSON and tests duplicate IDs.
3. Review the proposed files, decisions and checks. Ask what unfamiliar terms mean.
4. Approve implementation; ask /100x-build to follow the plan.
5. Inspect the tests and approve the specific safe check commands.
6. Use /100x-status and open .100x/report.md. Explain the bug and its regression test in your own words.

## Differences and limits

- Not a Claude plugin. No automatic session-start or stop hooks are installed.
  The Python engine still prints some upstream stop-guard wording; the wrapper
  explicitly notes that no OpenCode stop hook is active.
- The agent uses explicit completion checks; a model can ignore instructions.
  No claim of automatic enforcement. The wrapper refuses to use old receipts
  after plan edits; explicitly review/restart the plan to record fresh evidence.
- No model is hardcoded. The agent permission frontmatter uses OpenCode V1's
  `permission` fields for backwards compatibility; current V2 documentation
  says it translates these legacy fields. Project/user permission policies still apply.
- The installer and proof workflow have automated local tests; OpenCode itself
  was not available in the build environment, so CLI discovery and real model
  sessions must be smoke-tested on your desktop.
- Install per project. No global install, background plugin, network tool,
  model API call, auto-deployment or auto-push is required.
- Waivers are not passed tests. The original engine accepts them in its verdict;
  the workflow asks the agent to disclose them and not claim full proof.
- Checks only establish the assertions they actually test.

## Uninstall or upgrade

From the toolkit directory (not the target project):

```bash
python3 -B opencode/install.py uninstall --project "$HOME/100x-practice"
```

This removes only installed, unmodified files. It refuses modified files;
back them up and review them manually. Your application and .100x receipts
are preserved. To upgrade, uninstall using the same toolkit version, update
the toolkit, and install again.

## Validate

From toolkit root:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B -m unittest discover -s opencode/tests -v
```

Official OpenCode references: https://opencode.ai/docs/agents/,
https://opencode.ai/docs/skills/, https://opencode.ai/docs/commands/,
https://opencode.ai/docs/migrate-v1/.

Original source: https://github.com/RitOnchain/100x-claude-engineer (MIT).
Adapter based on fork commit `08032dd33c1d34a14095edff2a7f8b1a4604cc1b`.
See the root LICENSE.

## Current maintenance baseline

The subsequent live OpenCode V1 audit registered both agents, all seven commands
and all seven skills. All 24 engine tests and five adapter tests passed.
From the toolkit root, repeat registration using:

```bash
python3 -B opencode_doctor.py --bootstrap
```

See the root TOOLKIT_MAINTENANCE.md for regression and release discipline.
Real model responses and desktop-specific permission prompts remain untested.
