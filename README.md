# pleharness

An agent harness for the Kaggle competition
[Agent Harness on Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam).
It started as the kit's `minimal` sample, a single tool-calling loop, and is
being extended one measured change at a time. It runs on the Google-sponsored
`google-cloud/gemini-3.8-flash` model, so it needs no API key.

## How it works

`solve(session)` in `serve.py` runs two stages.

**The worker.** `agent()` sends a system prompt, the task instruction, and
three tools (`bash`, `read_file`, `write_file`). Each tool call runs in the
task container and its result goes back to the model with the remaining task
time, until the model answers without calling a tool.

**The acceptance gate.** That answer is not accepted as it stands. In the
baseline runs the loop stopped after a fraction of the time limit, with checks
that looked at file formats and not at the delivered values. So the gate does
the check from outside the worker's conversation, each role in a fresh
conversation of its own:

1. An extractor reads every requirement source of the task from start to end
   and writes an acceptance checklist under `/tmp/gate/reqs/`, one file per
   source and one line per requirement: where it is stated, the requirement
   with its value, hard or soft, and what in the deliverables shows it.
2. A reviewer gets the task, the checklist and the worker's summary. It opens
   the delivered files, pulls the delivered values out with commands, and
   checks them item by item, the hard items first. It replies `PASS`, or a
   numbered list of gaps followed by the items it did not get to. A review cut
   short by its step cap is therefore not a pass.
3. The gaps go back to the worker, which checks each one against its source,
   fixes the design or document, regenerates the affected deliverables, and
   answers again.

Steps 2 and 3 repeat for up to `GATE_ROUNDS` rounds while time remains; the
checklist is written once, and a later review starts from the earlier gaps and
the unchecked items. The extractor and the reviewer can write only under
`/tmp`. Each role has a cap on tool-calling turns, because every fix turn
re-reads the worker's whole conversation.

A first version had a single reviewer that derived the requirements itself.
It spent its turns re-reading the sources and the worker's scripts, found none
of the constraints the grader failed on three tasks, and answered `PASS` when
its turns ran out. The checklist and the "not checked" line come from that.

The rest is the `minimal` sample's loop: a reply cut off at the output limit is
continued, transient API failures are retried with backoff, old tool results
are trimmed when the endpoint reports a full context, and four minutes before
the deadline the model is asked for its summary.

## Settings

Set these under `env:` in `submission.yaml`.

| Variable | Default | Meaning |
|---|---|---|
| `GATE_ROUNDS` | `2` | Review-and-fix rounds. `0` gives the plain loop, for comparison runs. |
| `EXTRACT_STEPS` | `60` | Tool-calling turns the checklist may take |
| `REVIEW_STEPS` | `60` | Tool-calling turns one review may take |
| `FIX_STEPS` | `60` | Tool-calling turns one fix may take |
| `GATE_MIN_SEC` | `1200` | A round starts only with this much task time left |
| `FIX_MIN_SEC` | `600` | A review wraps up with this much time left, kept for the fix |
| `MAX_OUTPUT_TOKENS` | `32000` | Lower it for a model with a small context window |
| `REASONING_EFFORT` | the model's highest | Overrides the reasoning level |

## Files

| File | Purpose |
|---|---|
| `serve.py` | The worker loop, the acceptance gate, and the tool definitions |
| `taskbridge.py` | Serve protocol implementation, unchanged from the kit |
| `requirements.txt` | Pinned `openai` and `websockets` dependencies |
| `submission.yaml` | Model declaration, build command, and server startup command |

## License

Apache-2.0. `serve.py` and `taskbridge.py` derive from the samples in
[google-research/ple](https://github.com/google-research/ple).
