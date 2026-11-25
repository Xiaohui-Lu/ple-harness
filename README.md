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
under `/tmp`. The harness joins the files and logs the checklist.

**The worker.** `agent()` sends a system prompt, the task instruction with the
checklist, and three tools (`bash`, `read_file`, `write_file`). Each tool call
runs in the task container and its result goes back to the model with the
remaining task time, until the model answers without calling a tool.

**The audit.** That answer is not accepted as it stands. The worker is sent
back to write an audit file with one line per `HARD` item: the value it reads
out of the delivered file, and `PASS`, `FAIL` or `NA`. It fixes what fails.
The harness then reads the audit file itself and counts, in code, the `HARD`
items that have no line and the lines that still say `FAIL`. If there are any,
the worker gets them back by ID. This repeats for up to `GATE_ROUNDS` rounds.
An audit round has a cap on tool-calling turns, because each of its turns
re-reads the worker's whole conversation.

The rest is the `minimal` sample's loop: a reply cut off at the output limit is
continued, transient API failures are retried with backoff, old tool results
are trimmed when the endpoint reports a full context, and four minutes before
the deadline the model is asked for its summary.

## Why it is built this way

In the baseline runs the loop stopped after 3 to 17 percent of the time limit,
and its own checks looked at file formats, not at delivered values. Rules it
had read were not met in the deliverables, and requirement registers missed
rows.

Two earlier versions put the check into a reviewer with a fresh conversation.
The first reviewer derived the requirements itself; it spent its turns
re-reading the sources and the worker's scripts, caught none of the
constraints the grader failed on three tasks, and answered `PASS` when its
turns ran out. The second got a checklist from an extractor first. The
extractor was the cheap and thorough part: on the task measured it read all 12
sources in full and listed 248 requirements for $0.66 of a $5.31 run. The
reviewer was the
expensive and unreliable part: it reported nothing as unchecked while three
design constraints still failed. So the extractor stayed and moved to the
start, where the worker can design from its list; the check went back into the
worker's conversation, which already holds the context; and the count of what
was checked is done by the harness from a file, not taken from a model's word.

## Settings

Set these under `env:` in `submission.yaml`.

| Variable | Default | Meaning |
|---|---|---|
| `LEDGER` | `1` | `0` leaves out the checklist |
| `GATE_ROUNDS` | `2` | Audit rounds; `0` leaves out the audit. With both left out this is the plain loop, for comparison runs. |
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
