# READINGLIST

- Short description: not recorded
- Status: SCORE RELEASE — FAILED

3 of 4 receipt claims proven. Open `index.html` for the linked proof kit; verify it with `sha256sum -c SHA256SUMS`.

## Receipt

| Claim | Verdict | Recorded outcome | Proof |
|---|---|---|---|
| Lifecycle completed | PASS | 19 lifecycle commands executed; the run ended at 19-score-release. Completed with a named shortfall; see the verdict above. | [result.json](result.json) |
| External conformance suite passed | PASS | sh sources/full_test.sh exited 0. | [evidence/commands/16-test.stdout.log](evidence/commands/16-test.stdout.log) |
| Release score passed | FAIL | drydock score release exited 1. | [evidence/commands/19-score-release.stdout.log](evidence/commands/19-score-release.stdout.log) |
| Integrity verification passed | PASS | 503 files digested; verify with sha256sum -c SHA256SUMS. | [SHA256SUMS](SHA256SUMS) |

## Run facts

- Drydock: `1.0.0` (commit `3caf71f72cd747d0d88a1414f11b0cf4ea95cd5a`)
- Provider and model: `claude` / `claude-haiku-5-5`
- Platform: `Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.35` on Python `3.12.13`
- Run: `20261223.033100`
- Elapsed: 621.2s
- LLM calls: 15
- Tokens: cached 2,802,457; uncached 208; output 123,193
- LLM elapsed: 534.5s
- Build passes: 1; repairs: 6 attempts allowed
- Conformance: passed
- Advisory scores: acceptance=exit 0, build-report=exit 0, release=exit 1

## RUN SUMMARY

- Input specification: [`sources/reading-list.md`](sources/reading-list.md)
- Delivered Code: [`build/ReadingList/`](build/ReadingList)
- Test Results: [`evidence/commands/16-test.stdout.log`](evidence/commands/16-test.stdout.log)

## Shortfall

- Degraded: score release could not grade the project

## Commands

| # | Command | Exit | Elapsed | Output |
|---|---|---|---|---|
| 01-init | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock init ReadingList` | 0 | 0.1s | [stdout](evidence/commands/01-init.stdout.log) · [stderr](evidence/commands/01-init.stderr.log) |
| 02-import-sources | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock import ReadingList sources --format markdown` | 0 | 0.1s | [stdout](evidence/commands/02-import-sources.stdout.log) · [stderr](evidence/commands/02-import-sources.stderr.log) |
| 03-analyze | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock analyze ReadingList` | 0 | 14.2s | [stdout](evidence/commands/03-analyze.stdout.log) · [stderr](evidence/commands/03-analyze.stderr.log) · [llm](evidence/commands/03-analyze.llm.log) |
| 04-plan | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock plan ReadingList --override` | 0 | 177.0s | [stdout](evidence/commands/04-plan.stdout.log) · [stderr](evidence/commands/04-plan.stderr.log) · [llm](evidence/commands/04-plan.llm.log) |
| 05-plan-verify | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock plan verify ReadingList` | 0 | 0.4s | [stdout](evidence/commands/05-plan-verify.stdout.log) · [stderr](evidence/commands/05-plan-verify.stderr.log) |
| 06-after-plan-build-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build status ReadingList` | 0 | 0.1s | [stdout](evidence/commands/06-after-plan-build-status.stdout.log) · [stderr](evidence/commands/06-after-plan-build-status.stderr.log) |
| 07-after-plan-target-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status ReadingList` | 0 | 0.1s | [stdout](evidence/commands/07-after-plan-target-status.stdout.log) · [stderr](evidence/commands/07-after-plan-target-status.stderr.log) |
| 08-after-plan-workspace-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status` | 0 | 0.1s | [stdout](evidence/commands/08-after-plan-workspace-status.stdout.log) · [stderr](evidence/commands/08-after-plan-workspace-status.stderr.log) |
| 09-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status ReadingList --ready` | 0 | 0.1s | [stdout](evidence/commands/09-initial-ready.stdout.log) · [stderr](evidence/commands/09-initial-ready.stderr.log) |
| 10-initial-build-1 — Build every story that is ready, with repair calls on failed checks | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build ReadingList --override --repair-attempts 6` | 0 | 369.1s | [stdout](evidence/commands/10-initial-build-1.stdout.log) · [stderr](evidence/commands/10-initial-build-1.stderr.log) · [llm](evidence/commands/10-initial-build-1.llm.log) |
| 11-initial-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status ReadingList --ready` | 1 | 0.1s | [stdout](evidence/commands/11-initial-ready.stdout.log) · [stderr](evidence/commands/11-initial-ready.stderr.log) |
| 12-initial-complete — Confirm every story is implemented (status --check) | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status ReadingList --check` | 1 | 0.1s | [stdout](evidence/commands/12-initial-complete.stdout.log) · [stderr](evidence/commands/12-initial-complete.stderr.log) |
| 13-after-initial-build-build-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock build status ReadingList` | 0 | 0.1s | [stdout](evidence/commands/13-after-initial-build-build-status.stdout.log) · [stderr](evidence/commands/13-after-initial-build-build-status.stderr.log) |
| 14-after-initial-build-target-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status ReadingList` | 0 | 0.2s | [stdout](evidence/commands/14-after-initial-build-target-status.stdout.log) · [stderr](evidence/commands/14-after-initial-build-target-status.stderr.log) |
| 15-after-initial-build-workspace-status — Status snapshot for the report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock status` | 0 | 0.1s | [stdout](evidence/commands/15-after-initial-build-workspace-status.stdout.log) · [stderr](evidence/commands/15-after-initial-build-workspace-status.stderr.log) |
| 16-test | `sh sources/full_test.sh` | 0 | 1.3s | [stdout](evidence/commands/16-test.stdout.log) · [stderr](evidence/commands/16-test.stderr.log) |
| 17-score-acceptance | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock score ac ReadingList` | 0 | 16.8s | [stdout](evidence/commands/17-score-acceptance.stdout.log) · [stderr](evidence/commands/17-score-acceptance.stderr.log) |
| 18-score-build-report | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock score build ReadingList` | 0 | 0.1s | [stdout](evidence/commands/18-score-build-report.stdout.log) · [stderr](evidence/commands/18-score-build-report.stderr.log) |
| 19-score-release | `/home/barlo/projects/drydock/.venv/bin/python3 -m drydock score release ReadingList` | 1 | 40.9s | [stdout](evidence/commands/19-score-release.stdout.log) · [stderr](evidence/commands/19-score-release.stderr.log) · [llm](evidence/commands/19-score-release.llm.log) |

## Evidence

- [`evidence/commands/`](evidence/commands) — stdout and stderr of every command
- [`evidence/prompts/`](evidence/prompts) — the assembled prompt for every LLM call
- [`evidence/provider_raw/`](evidence/provider_raw) — unmodified provider transcripts
- [`evidence/llm_logs/`](evidence/llm_logs) — call banners and token accounting
- [`result.json`](result.json) — the machine-readable record of this run
