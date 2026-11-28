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
writes a checklist under `/tmp/checklist/reqs/`, one file per source and one
line per requirement: an ID, where it is stated, the requirement with its
value, `HARD` or `SOFT`, and what in the deliverables shows it. It can write
only under `/tmp`, and it is told to work from the task's files only. It has
`EXTRACT_STEPS` tool-calling turns (60): its prompt says so, and 15 turns
before the cap the harness adds a reminder to its tool result to write down
every source it has read. The harness joins the files, counts them itself
instead of taking the extractor's count, logs the checklist, and gives it to
the worker as a list to find missed requirements with, not to copy into a
deliverable.

**The worker.** `agent()` sends a system prompt, the task instruction with the
checklist, and four tools (`bash`, `read_file`, `write_file`, `view_image`).
Each tool call runs in the task container and its result goes back to the
model with the remaining task time, until the model answers without calling a
tool. `view_image` reads an image file or a PDF from the container, renders the
page, or a region of it to zoom in, in the harness itself (Pillow and
pypdfium2), and sends it to the model as an image, so it works whatever the
task's container has installed. `read_file` answers a picture, a PDF or a ZIP
file with a pointer to `view_image` or a command instead of its bytes.

**The task's own tools.** Some tasks come with MCP servers for the project's
applications, such as a work-package tracker, mail or a document editor.
`connect_mcp()` lists their tools through the kit's `taskbridge.MCPClient`.
Up to 40,000 characters of tool definitions go to the model as functions of
their own. A larger set is listed in the system prompt by name only, and the
model calls `mcp_find` to see a tool's parameters and `mcp_call` to run it.
The extractor gets the same tools, with the instruction to read through them
and not to create or change anything.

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
definition. With that wording, on the eight development tasks that have a
plain-loop run (one run each, two for `division-26-specifications`):

| Task | Plain loop | With the checklist |
|---|---|---|
| `data-center-site-model` | 1.000; $1.52 | 1.000; $2.23 |
| `heat-rejection-life-cycle-cost` | 0.690; $4.34 | 0.995; $9.28 |
| `frame-extension-method` | 0.360; $1.56 | 0.439; $1.99 |
| `mv-conveyance-study` | 0.259; $3.94 | 0.283; $6.10 |
| `eor-review-corrections` (local judge) | 0.230; $3.78 | 0.255; $5.35 |
| `division-26-specifications` | 0.169; $4.96 | 0.204 and 0.186; $5.25 and $4.33 |
| `wind-diaphragm-shear` | 0.183; $2.70 | 0.173; $4.58 |
| `data-hall-mep-routing` | 0.000; $7.48 | 0.000; $13.79 |
| Mean | 0.361; $3.79 | 0.418; $6.01 |

Most of the gain is in the register. Recall of the hard rules rose on four of
the five tasks where the grader reports it (0.35 to 0.71 and 0.65 on
`division-26-specifications`; complete on `frame-extension-method`, where the
one rule the plain loop left out had capped 4 fully compliant scenarios at
0.25 each). On `wind-diaphragm-shear` it got worse: the worker copied the
checklist's way of citing a source, and 17 rows cite clauses the grader cannot
find in the document. Over half of the mean gain is `heat-rejection-life-cycle-cost`
alone, where the same loop has also scored 0.379, so it is not good evidence.

The cost rose 59%, much more than the checklist itself ($0.5 to $0.9 a task).
The worker took more steps on all eight tasks (170 to 235 on average), and
every step resends the whole history, so the last calls carry 460,000 to
700,000 tokens. That is the next thing to fix.

**Compaction (off by default).** With `COMPACT_AT` set, once the worker's
prompt passes that many tokens it writes its notes to a file, and its
conversation restarts from the task, the checklist and the notes. Replaying
the eight runs above at 200,000 tokens predicted a 31% lower worker cost, if
the worker behaved the same. It did not:

| Task | Without | Compaction at 200,000 tokens |
|---|---|---|
| `wind-diaphragm-shear` | 0.173; 186 steps; $4.58 | 0.129; 223 steps; $3.39 |
| `division-26-specifications` | 0.186; 200 steps; $4.33 | 0.205; 684 steps; $10.66 |
| `mv-conveyance-study` | 0.283; 270 steps; $6.10 | 0.165; 399 steps; $5.75 |

A step cost 28 to 38 percent less, as the replay said, but the worker took more
steps. After a restart it checked its work again from the start, found small
things to fix and went on fixing them. On `division-26-specifications` it
compacted four times before it answered. The lower `mv-conveyance-study`
score comes from one field: cable sizes written as `500 kcmil AL`, which the
grader could not match to the cable data, failed four to nine checks on each
item.
That may not be the compaction's doing. Compaction stays in the code as a
switch.

**Dropping old thought signatures (off by default).** Gemini returns a thought
signature with each turn, and every later call pays for it as input tokens, as
many as the turn's reasoning took. With `DROP_SIGNATURES=1` only the newest
turn keeps its signature. A replay of the eight runs put the saving at 12
percent: a signature removed was only being read from cache at a tenth of the
price, and the turns after it have to be cached again at full price. But
after five or six turns without signatures Gemini stopped
reasoning: 94 to 98 percent of its calls had no reasoning, where before every
call had some.

| Task | Without | Old signatures dropped |
|---|---|---|
| `wind-diaphragm-shear` | 0.173; 186 steps; $4.58 | 0.000; 212 steps; $2.82 |
| `division-26-specifications` | 0.186; 200 steps; $4.33 | 0.221; 576 steps; $15.10 |
| `mv-conveyance-study` | 0.283; 270 steps; $6.10 | 0.227; 249 steps; $3.59 |

Without reasoning, 24 of the 52 register rows on `wind-diaphragm-shear` cited
clauses the grader cannot find in the document, too many for any scenario to
score. `division-26-specifications` went on for 576 steps, to a prompt of
591,000 tokens. The two runs that cost less did so because the model stopped
reasoning, and both scored lower. So the switch is off. In a 30-step test
the model kept reasoning when the newest 10 turns kept their signatures, but
by the same replay that saves 5 percent at most, less than one run varies
from the next.

**Looking at drawings.** Without a way to see a picture, the worker on
`data-hall-mep-routing`, whose inputs are seven PNG drawings and whose
container has no image library, wrote a PNG decoder and printed the drawings
as ASCII art for 185 steps. It read 8 cooling units where there are 22 and
put north at the bottom. With `view_image` it looked at each sheet whole and
then zoomed into 3 to 5 regions of it, 73 views in all:

| Task | Without | With `view_image` |
|---|---|---|
| `data-hall-mep-routing` | 0.000; 428 steps; $13.79; nothing connected, 43,475 clashes | 0.000; 254 steps; $3.84; every row and all 22 units connected, 33 clashes |
| `division-26-specifications` | 0.186; 200 steps; $4.33 | 0.164; 192 steps; $4.32; no views |

The drawings are now read right: the connectivity gate passed for the first
time. The task still scores 0 because of 33 hard clashes: 31 where segments of
one service run into each other at a junction, by up to 342 mm, and 2 where a
sprinkler head sits in a column. The worker ran its own clash test on the final
model and it reported none: the test built a new, empty geometry tree and never
put the model's elements into it, so it could not report anything. On a task
that needs no pictures the tool was not used and cost nothing; the lower
score is within what that task varies from run to run (0.164 to 0.221 over
five runs of near-identical harnesses).

**A check that cannot fail.** Two lines went into the worker's system prompt
after that run. One: when a check the worker wrote reports no problem, it first
runs the check on a copy it broke on purpose and confirms that the fault is
reported. The other: it works only from the task's own files and does not
search the machine for graders, tests or reference answers. The worker had run
`find / -name "*grader*"` in that run; the task container holds nothing of the
kind, but it should not look.

| Task | Before | With the two lines |
|---|---|---|
| `data-hall-mep-routing` | 0.000; 254 steps; $3.84; 33 clashes | 0.585; 283 steps; $6.65; no clashes |
| `frame-extension-method` | 0.439; 136 steps; $1.99 | 0.372; 143 steps; $2.25 |

On `data-hall-mep-routing` the worker's clash test now held all 279 elements.
It found 8 clashes in its own model and fixed them, then moved a column into a
rack and confirmed that the test reported it. It tried two more of its checks
on broken input the same way, and found on the way that one of its scripts
read coordinates from a geometry object that had already been freed. This is
one run, and the clash test was built right before it was tried on the broken
copy, so not all of the gain is the prompt's. `frame-extension-method` did not
get worse: its pass rates differ from the earlier run in one family, the width
of the scaffold platform, a design choice that went each way in three of six
runs of this task; an earlier run with the same choice also scored 0.372. The
second line did not stop every wide search: in this run the worker saw the
checklist's working directory under `/tmp` and ran one `find /` over file
names like it. It did not look for graders.

**Tasks that ask for something in an application.** Until this change the
harness ignored a task's MCP servers, and the kit's check warned about it.
One public task asks for a work package in the project tracker, which no file
in the container can stand in for. With the tools connected the kit's MCP
check passes, and three rubric tasks ran for the first time, judged locally by
Gemini 3.8 Flash, not by the official judge, so the scores are a reference
only:

| Task | Task tools | Score | Steps | Cost |
|---|---|---|---|---|
| `landscape-sheet-revision` | none | 0.714 | 110 | $1.83 |
| `fire-solve-convergence` | 141, by name | 0.271 | 143 | $2.04 |
| `backfeed-energization-reply` | 353, by name | 0.131 | 134 | $2.78 |

On `backfeed-energization-reply` the extractor made 18 calls to the task's
tools and changed nothing; the worker made 20, created the work package, read
it back, and checked its reply with the document tool. The low score is the
engineering, not the tools: the worker read the schedules that hold the
faults and did not see them as faults. On `fire-solve-convergence` the
worker called none of the 141 tools, because every input is also a file; the
kit's `custom-openai` sample on the same model scored 0.240 there.

## Settings

Set these under `env:` in `submission.yaml`.

| Variable | Default | Meaning |
|---|---|---|
| `LEDGER` | `1` | `0` leaves out the checklist |
| `GATE_ROUNDS` | `0` | Audit rounds after the worker answers. With this at `0` and `LEDGER=0` it is the plain loop, for comparison runs. |
| `EXTRACT_STEPS` | `60` | Tool-calling turns the checklist may take |
| `AUDIT_STEPS` | `60` | Tool-calling turns one audit round may take |
| `GATE_MIN_SEC` | `1200` | The checklist and an audit round need this much task time left |
| `COMPACT_AT` | `0` | Prompt tokens at which the worker writes notes and its conversation restarts from the task and the notes. `0` never compacts. |
| `COMPACT_MIN_SEC` | `600` | No compaction with less task time left than this |
| `DROP_SIGNATURES` | `0` | `1` sends a Gemini thought signature back with the newest model turn only. The model then stops reasoning. |
| `MAX_OUTPUT_TOKENS` | `32000` | Lower it for a model with a small context window |
| `REASONING_EFFORT` | the model's highest | Overrides the reasoning level |

## Files

| File | Purpose |
|---|---|
| `serve.py` | The checklist, the worker loop, the audit, and the tool definitions |
| `taskbridge.py` | Serve protocol implementation, unchanged from the kit |
| `requirements.txt` | Pinned `openai`, `websockets`, `pillow` and `pypdfium2` dependencies |
| `submission.yaml` | Model declaration, build command, and server startup command |

## License

Apache-2.0. `serve.py` and `taskbridge.py` derive from the samples in
[google-research/ple](https://github.com/google-research/ple).
