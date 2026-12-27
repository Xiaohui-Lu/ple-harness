# pleharness

An agent harness for the Kaggle competition
[Agent Harness on Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam).
It started as the kit's `minimal` sample, a single tool-calling loop, and is
being extended one measured change at a time. It runs on the Google-sponsored
`google-cloud/gemini-3.8-flash` model, so it needs no API key.

## How it works

`solve(session)` in `serve.py` has five parts; the last one is off by default.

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

**The review of records.** Some tasks have the engineer review, accept or
answer for work done by others, and that work is on file as records: schedules,
logs, calculation sheets, settings. A scout in a conversation of its own
(`SCOUT_STEPS` turns, 12) reads the task and the file list and answers with
those records, one per line with what each has to comply with, or with `NONE`
when the task only asks for new work. Its answer is the list, so there is no
file it can fail to write. Each record, at most `REVIEW_FILES` (8), then goes
to a reviewer in a conversation that holds the task and that one record
(`REVIEW_STEPS` turns, 20). The reviewer has the extractor's tools, reads the
record from start to end, opens what governs it, and answers one line per
item: the requirement and where it is stated, what the record shows, and
`COMPLIES`, `DOES NOT COMPLY` or `CANNOT TELL`. The harness logs the list and
every answer whole, writes the answers to `/tmp/review/findings.md`, and adds
them to the worker's instructions as leads to confirm, not as conclusions.
Findings of more than 60,000 characters go to the worker without their
`COMPLIES` lines (the file keeps them), so that a cut at the end does not take
the last records' `DOES NOT COMPLY` lines; neither measured run reached that
length. `REVIEW=0` leaves this out.

**The worker.** `agent()` sends a system prompt, the task instruction with the
checklist and the findings, and four tools (`bash`, `read_file`, `write_file`, `view_image`).
Each tool call runs in the task container and its result goes back to the
model with the remaining task time, until the model answers without calling a
tool. `view_image` reads an image file or a PDF from the container, renders the
page, or a region of it to zoom in, in the harness itself (Pillow and
pypdfium2), and sends it to the model as an image, so it works whatever the
task's container has installed. `read_file` answers a picture, a PDF or a ZIP
file with a pointer to `view_image` or a command instead of its bytes.

Whether an endpoint takes pictures over Chat Completions cannot be told before
the call, and a 400 used to end the task. Now, when a request that carries
pictures is refused (400, 413, 415 or 422, and not for a full context), the
harness replaces the pictures with a line telling the model to read the file
with code, and makes the call again. After two such refusals `view_image`
answers with that line and sends no more pictures. Tried through the local
proxy with a picture whose bytes are not an image: Vertex AI answered 400, and
the second call went through. Whether the competition's gateway takes pictures
is still not known; this only keeps a task alive if it does not.

**The task's own tools.** Some tasks come with MCP servers for the project's
applications, such as a work-package tracker, mail or a document editor.
`connect_mcp()` lists their tools through the kit's `taskbridge.MCPClient`.
Up to 40,000 characters of tool definitions go to the model as functions of
their own. A larger set is listed in the system prompt by name only, and the
model calls `mcp_find` to see a tool's parameters and `mcp_call` to run it.
The extractor gets the same tools, with the instruction to read through them
and not to create or change anything.

**A file as a tool argument.** A tool that stores a file takes the whole file
as one base64 string, and a model cannot type a file out. A string argument
written as `@base64:<path>` or `@text:<path>` is replaced by the harness with
that file's content before the call, and the note on the task's tools says so.
Without it, on both public tasks run so far that ask for a document in the
project's file store, the worker retyped or rebuilt the file to make it fit an
argument and then looked for other ways in: it read the tool server's code,
looked for credentials and tried the service directly. One run of
`pre-application-capacity-response` before and one after, judged by Claude
Opus 5.5: calls to the upload tool 5 and 1; worker commands reaching outside
the task's folders 7 and 0; the file in the application a rebuilt copy of
10,131 bytes and then the delivered file itself, 60,254 bytes; harness cost
$3.56 and $1.83; score 0.205 and 0.179, where the two rubric lines that
changed are one for the stored file (now passed) and one for the wording of
the reply. The change takes away wasted turns and the wandering. It does not
raise the score.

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
second line was in the worker's prompt only, and in this run it was the
extractor that ran one `find /` for file names like `*audit*` and `*gate*`.
That is taken up below.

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

**What those runs showed.** Reading the last four runs above turned up six
things to change. All are in the prompts or in the extractor's loop, and none
names a task.

| Seen in the runs | Change |
|---|---|
| The extractor looked around the machine: a `find /` for names like `*grade*` and `*audit*` in three of the four runs, the shell history in one, `ls /tests` in one. The line against it was in the worker's prompt only. It found nothing | The extractor's prompt carries the same line. Its folder is `/tmp/checklist`, and its prompt no longer speaks of an audit |
| On tasks with dozens of small files the extractor read for almost all of its 60 turns and had 3, 1 and 6 sources written when the cap came | Its prompt states the budget, the harness adds a reminder to the tool result 15 turns before the cap, and it counts the files itself |
| The worker left its scripts next to the deliverable, and the judge received them with it | Scripts, drafts and test copies go under `/tmp/work` |
| The worker tried to open an application's database directly when a tool did not show a field it wanted | The note on the task's tools says to reach an application only through them |
| A value rounded for the report was fed into the next step, and five rubric lines that follow from it failed. The kit's sample had made the same mistake in the same place | The worker is told to carry full precision through a chain of calculations and to round a limit to its safe side |
| Asked to answer for work done by others, the worker read the records and repeated them | The worker is told to check work under review against the governing code, row by row |

One run of each task with all six changes (rubric tasks judged locally by
Gemini 3.8 Flash, a reference only):

| Task | Before | After |
|---|---|---|
| `frame-extension-method` | 0.372; 143 steps; $2.25 | 0.360; 135 steps; $1.84 |
| `landscape-sheet-revision` | 0.714; 110 steps; $1.83 | 0.753; 140 steps; $2.40 |
| `fire-solve-convergence` | 0.271; 143 steps; $2.04 | 0.326; 152 steps; $2.47 |
| `backfeed-energization-reply` | 0.131; 134 steps; $2.78 | 0.164; 118 steps; $1.72 |

| What the change was for | Before | After |
|---|---|---|
| Runs with a command outside the task's folders and `/tmp` | 4 of 4 | 0 of 4 |
| Source files the extractor wrote, in the order of the table above | 14, 3, 1, 6 | 16, 24, 20, 18 |
| Lines in the checklist | 226, 45, 17, 47 | 192, 212, 116, 103 |
| Files handed to the judge that the task did not ask for (`landscape-sheet-revision`) | 2 | 0 |
| Attempts to reach an application's database (`backfeed-energization-reply`) | 5 | 0 |
| Rubric lines that follow from the unrounded value (`fire-solve-convergence`) | 0 of 5 pass | 0 of 5 pass |
| Faults in the reviewed records that the reply names (`backfeed-energization-reply`) | 0 of 3 | 0 of 3 |

The four changes to how the harness behaves did what they were for. The two
sentences about the engineering did not. On `fire-solve-convergence` the
worker now writes the exact values next to the rounded ones and rounds the
limits to the safe side, but it still takes the two-decimal figure as the
input to the next step. On `backfeed-energization-reply` the reply checks
ratings and sizes by calculation and still passes the three items. A probe
outside the harness sent the same model only the four schedules the worker
had read: asked about the three rows, it named every fault with its article
in both tries, and asked openly what stands in the way, it named two of the
three. In the task, with the rest of the project's records in the
conversation, it named none in two runs. The knowledge is there, and a
sentence in the system prompt does not bring it to bear. A pass over the
records under review in a conversation of its own does, on this task; it is
the last change described in this section.

`frame-extension-method` has the design of its best run and the score of its
baseline: the register leaves out one hard rule that carries no number, which
caps four items at 0.25 that scored 0.84 to 0.91 when the row was there. The
checklist had the rule. One run cannot tell a change in behaviour from the
variation between runs, so the task was run once more on the same code:

| Run of `frame-extension-method` | Score | Expected rows in the register | Hard rules left out | Tool calls that open the checklist file |
|---|---|---|---|---|
| Four earlier runs with a checklist | 0.372 to 0.439 | 55 to 58 of 60 | none | 5 to 21 |
| With the six changes, first run | 0.360 | 53 of 60 | 1 | 0 |
| With the six changes, second run; 143 steps; $2.47 | 0.432 | 58 of 60 | none | 6 |

The second run registers the rule, and its four compliant items score 0.74 to
0.88. The miss is variation between runs: once in six runs of this task with a
checklist. It was the one run in which the worker did not open the checklist
file. The whole list is in the worker's instructions as well, so this is a
coincidence noted, not a cause shown. The two scores from the same code are
0.072 apart, about what the checklist itself gained on this task (0.360 to
0.439). That is why the tables here count what a change was for and do not
lean on the score of one run.

**The review of records.** The probe above said where the failure sits: the
model knows the code, and in the worker's long conversation the knowledge does
not reach the rows it reads. So the records go to conversations of their own
before the worker starts (see "How it works"). The review was first run alone,
on the task's files without a worker, because that costs less than half of a
task run and answers two of the three ways it can fail: the scout not listing the
right records, and a reviewer reading them and finding nothing.

| Review alone, no worker | Records the scout listed | What the reviewers returned | Cost |
|---|---|---|---|
| `backfeed-energization-reply`, first try | none: it read files for all 12 turns, began on the task itself, and wrote no list | nothing to review | $0.22 |
| `backfeed-energization-reply`, scout's answer is the list | 4 | 5 "does not comply", 2 "cannot tell", 72 "complies"; all 3 faults the rubric asks about are among the 5, each with its article | $1.25 |
| `fire-solve-convergence` | 6 | 81 "does not comply", 15 "cannot tell", 108 "complies"; none of the 6 rubric lines within reach is among them | $1.42 |
| Four design tasks, scout only | `NONE` in all four | no review | $0.00 to $0.03 each |

The first try failed the way the extractor once had: reading until the turns
ran out. The scout now answers with the list instead of writing a file, and
its prompt says a file's name and first lines are enough. When it answers
`NONE` the worker's instructions are the same text as without the review, so
a design task cannot do worse for it.

Then one run of each task with the review on (rubric tasks, judged locally by
Gemini 3.8 Flash, a reference only):

| Task | Two runs before | With the review |
|---|---|---|
| `backfeed-energization-reply` | 0.131; 134 steps; $2.78 and 0.164; 118 steps; $1.72 | 0.820; 203 steps; $2.93 |
| `fire-solve-convergence` | 0.271; 143 steps; $2.04 and 0.326; 152 steps; $2.47 | 0.341; 258 steps; $3.55 |

| What the change was for | Before, both runs | With the review |
|---|---|---|
| Rubric points on the faults in the reviewed records (`backfeed-energization-reply`) | 0 of 51 | 40 of 51 |
| Faults in the reviewed records that the reply names | 0 of 3 | 3 of 3, one with another article than the rubric asks for |
| Rubric points that passed in the run before and pass again | | 10 of 10 and 42 of 42 |
| Rubric points within a reviewer's reach on `fire-solve-convergence` | 0 of 42 | 0 of 42 |
| Rubric points the review cannot reach, as a control (`fire-solve-convergence`) | 0 of 43 | 0 of 43 |
| "Does not comply" lines the worker checked and did not take over (`backfeed-energization-reply`) | | 1 of 5 |

Each of the four deficiencies in the reply is a line of one reviewer's answer,
with the same item and article, so the gain comes from the review and not from
the variation between runs. The worker treated the lines as leads: it read the
findings in its fourth call, and for the fifth line it wrote the opposite of
what the reviewer had said. The 11 points that did not move are one fault
whose reviewer gave a different reason in this run than in the run of the
review alone, where it gave the one the rubric asks for.

On `fire-solve-convergence` the review changed nothing that is scored and
cost $1.08 more. Its reviewers pass a setting whose convention is wrong and a
value that is not in the record it is said to come from, though the prompt
names convention and source among the things to check. A row that breaks an
article the model knows is found when the row is looked at alone; a value
that has to be derived again to be doubted is not. That limit is the model's.

The review took $1.10 of the $2.93 and $1.22 of the $3.55, and 20 to 25 minutes
each. Two things are not measured yet: a second run of
`backfeed-energization-reply`, and the review without the earlier sentence
that tells the worker to check work under review row by row, which stays in
its prompt.

## After the exported run

The 29 exports in `artifacts/` were produced by commit `5a477a7`. Six small
changes came after it, one commit each. Each was tested on a copy first, on
the tasks where its failure had shown, one run each.

| Change | The failure it is for | Before | After |
|---|---|---|---|
| The Claude cache mark goes on the last content block of a picture message | After `view_image` the next call was not read from cache (Claude Opus 5.5, `data-hall-mep-routing`) | 36 uncached calls, $11.94 | 0, $3.73 |
| A reviewer is reminded to answer five turns before its cap (`REVIEW_WARN`) | A review conversation read until its cap and returned nothing: 3 of 139 in earlier runs | | 10 of 10 answered |
| A token budget for the task (`TOKEN_BUDGET`) | Stage 2 stops a task at 100 million tokens; the harness kept no count | | Walked through on the smoke task with a budget of 2,500 |
| Worker prompt: a file put into an application is also saved in the task folder | The deliverable existed only inside the application (`solar-witness-test-package`, three program-graded criteria) | 0 of 3 | 3 of 3 |
| Worker prompt: no signature in a named person's name | The worker typed "/s/" and a name for named engineers and managers | "/s/" lines for three people | blank signature blocks |
| A finding the worker confirms is stated as a non-compliance | The review found a breach and the reply turned it into advice to "verify" (`backfeed-energization-reply`, the 51 points the review can reach) | 23 | 51 |

The last row is one run against one run; two earlier runs of the same task
scored 42 and 42 of those 51 points, so part of the difference is variance.

A seventh change was tested and left out. A prompt sentence told the worker
to check a hard requirement as it is worded and not to hand in a design that
passes only on an assumption about what the grader ignores. It was aimed at
the routing tasks, where the worker leaves overlapping pipe joints out of its
own clash check. With the first wording both routing runs took a note about
metres literally and wrote a model collapsed to the origin. With a second
wording, limited to the scope of the worker's own check, the check still
left the joints out (26 hard clashes, score 0).

## Later runs

These results came after this README was written; the Kaggle write-up has the
details.

- All 29 tasks ran again on the submitted code: mean 0.311 (exported run 0.327).
- `data-hall-mep-routing`: with the broken-copy rule the clash check held in
  2 of 8 runs; the other six scored 0.
- `data-center-site-model`: 0 in 2 of 5 runs of the submitted code (a road
  through two buildings that the worker's check did not cover).
- `division-26-specifications`: 0 in 1 of 11 runs (sections written from
  scratch instead of edited from the guide specification).

## Settings

Set these under `env:` in `submission.yaml`.

| Variable | Default | Meaning |
|---|---|---|
| `LEDGER` | `1` | `0` leaves out the checklist |
| `REVIEW` | `1` | `0` leaves out the review of records |
| `REVIEW_FILES` | `8` | Records reviewed at most; `0` runs the scout alone |
| `SCOUT_STEPS` | `12` | Tool-calling turns the scout may take to list the records |
| `REVIEW_STEPS` | `20` | Tool-calling turns the review of one record may take |
| `REVIEW_WARN` | `5` | Turns before that cap at which a reviewer is reminded to answer |
| `TOKEN_BUDGET` | `85000000` | Prompt plus completion tokens of all roles after which the step under way wraps up; `0` is no limit |
| `GATE_ROUNDS` | `0` | Audit rounds after the worker answers. With this at `0`, `LEDGER=0` and `REVIEW=0` it is the plain loop, for comparison runs. |
| `EXTRACT_STEPS` | `60` | Tool-calling turns the checklist may take |
| `EXTRACT_WARN` | `15` | Turns before that cap at which the extractor is reminded to write down what it has read |
| `AUDIT_STEPS` | `60` | Tool-calling turns one audit round may take |
| `GATE_MIN_SEC` | `1200` | The checklist, the review and an audit round each need this much task time left |
| `COMPACT_AT` | `0` | Prompt tokens at which the worker writes notes and its conversation restarts from the task and the notes. `0` never compacts. |
| `COMPACT_MIN_SEC` | `600` | No compaction with less task time left than this |
| `DROP_SIGNATURES` | `0` | `1` sends a Gemini thought signature back with the newest model turn only. The model then stops reasoning. |
| `MAX_OUTPUT_TOKENS` | `32000` | Lower it for a model with a small context window |
| `REASONING_EFFORT` | the model's highest | Overrides the reasoning level |

## Files

| File | Purpose |
|---|---|
| `serve.py` | The checklist, the review of records, the worker loop, the audit, and the tool definitions |
| `taskbridge.py` | Serve protocol implementation, unchanged from the kit |
| `requirements.txt` | Pinned `openai`, `websockets`, `pillow` and `pypdfium2` dependencies |
| `submission.yaml` | Model declaration, build command, and server startup command |

## License

Apache-2.0. `serve.py` and `taskbridge.py` derive from the samples in
[google-research/ple](https://github.com/google-research/ple).
