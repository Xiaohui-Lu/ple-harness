# pleharness

An agent harness for the Kaggle competition
[Agent Harness on Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam).
It started as the kit's `minimal` sample, a single tool-calling loop, and is
being extended one measured change at a time. It runs on the Google-sponsored
`google-cloud/gemini-3.8-flash` model, so it needs no API key.

## How it works

`solve(session)` in `serve.py` runs three stages.

**The checklist.** Before the work starts, an extractor in a conversation of
its own reads every requirement source of the task from start to end and
writes a checklist under `/tmp/gate/reqs/`, one file per source and one line
per requirement: an ID, where it is stated, the requirement with its value,
`HARD` or `SOFT`, and what in the deliverables shows it. It can write only
under `/tmp`. The harness joins the files, logs the checklist, and gives it to
the worker as a list to find missed requirements with, not to copy into a
deliverable.

**The worker.** `agent()` sends a system prompt, the task instruction with the
checklist, and three tools (`bash`, `read_file`, `write_file`). Each tool call
runs in the task container and its result goes back to the model with the
remaining task time, until the model answers without calling a tool.

**The audit (off by default).** With `GATE_ROUNDS` above 0 the worker's answer
is not accepted as it stands. The worker is sent back to write an audit file
with one line per `HARD` item: the value it reads out of the delivered file,
and `PASS`, `FAIL` or `NA`. It fixes what fails. The harness then reads the
audit file itself and counts, in code, the `HARD` items that have no line, the
lines that still say `FAIL`, and the `PASS` lines whose evidence names another
file than the checklist names for the item. Those go back to the worker by ID.

The rest is the `minimal` sample's loop: a reply cut off at the output limit is
continued, transient API failures are retried with backoff, old tool results
are trimmed when the endpoint reports a full context, and four minutes before
the deadline the model is asked for its summary.

## Why it is built this way

In the baseline runs the loop stopped after 3 to 17 percent of the time limit,
and its own checks looked at file formats, not at delivered values. Rules it
had read were not met in the deliverables, and requirement registers missed
rows. Four versions of a check before finishing were measured on one task,
`frame-extension-method`, where the plain loop scores 0.360 for $1.56:

| Version | Score | Hard rules missing from the register | Cost |
|---|---|---|---|
| A reviewer in a fresh conversation | 0.360 | 3 | $2.96 |
| An extractor's checklist, then that reviewer | 0.358 | 2 | $5.31 |
| The checklist before the work, then a self-audit the harness counts | 0.372 | 0 | $2.38 |
| The same, and audit evidence must come from the file the checklist names | 0.413 | 0 | $4.20 |

What did not hold up is the check. The reviewer spent its turns re-reading the
sources and answered `PASS` when they ran out. The self-audit is cheaper and
the harness can count its lines, but the model marks its own design as
compliant: asked for evidence it first cited the register, and once the
harness sent those lines back it restated the conclusion without numbers. No
version caught one of the three design constraints the grader fails. So the
audit is off by default; it stays in the code as a switch for a stronger model.

What held up is the checklist, once the worker is told how to use it. The
extractor reads every requirement source in full, for $0.55 on the 12 sources
of `frame-extension-method`. The first wording told the worker to build any
register from the checklist. On `division-26-specifications` it copied all 460
lines into the register, and the register's recall of the hard rules fell from
0.35 to 0.06. The wording now says the checklist is a working aid that never
goes into a deliverable, and that a register follows the task's own
definition. With that wording:

| Task | Plain loop | With the checklist |
|---|---|---|
| `division-26-specifications` | 0.169; register recall of hard rules 0.35; $4.96 | 0.204; 0.71; $5.25 |
| `frame-extension-method` | 0.360; one hard rule not registered; $1.56 | 0.439; none missing; $1.99 |

On `frame-extension-method` the gain comes from the register. The plain loop's
design met every hard constraint in 4 of the 31 scenarios, but the one rule it
left out of the register capped each of those at 0.25. Each configuration has
run once so far, and single scores vary a lot between runs.

## Settings

Set these under `env:` in `submission.yaml`.

| Variable | Default | Meaning |
|---|---|---|
| `LEDGER` | `1` | `0` leaves out the checklist |
| `GATE_ROUNDS` | `0` | Audit rounds after the worker answers. With this at `0` and `LEDGER=0` it is the plain loop, for comparison runs. |
| `EXTRACT_STEPS` | `60` | Tool-calling turns the checklist may take |
| `AUDIT_STEPS` | `60` | Tool-calling turns one audit round may take |
| `GATE_MIN_SEC` | `1200` | The checklist and an audit round need this much task time left |
| `MAX_OUTPUT_TOKENS` | `32000` | Lower it for a model with a small context window |
| `REASONING_EFFORT` | the model's highest | Overrides the reasoning level |

## Files

| File | Purpose |
|---|---|
| `serve.py` | The checklist, the worker loop, the audit, and the tool definitions |
| `taskbridge.py` | Serve protocol implementation, unchanged from the kit |
| `requirements.txt` | Pinned `openai` and `websockets` dependencies |
| `submission.yaml` | Model declaration, build command, and server startup command |

## License

Apache-2.0. `serve.py` and `taskbridge.py` derive from the samples in
[google-research/ple](https://github.com/google-research/ple).
