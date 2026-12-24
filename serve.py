# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# Modified by Xiaohui Lu, 2026: the loop of the `minimal` sample became
# `agent()`; the requirements checklist, the audit against it, the
# view_image tool, the compaction into notes and the dropping of old thought
# signatures are new.

"""A tool-calling loop with a requirements checklist and a review of records.

1. The checklist. Before the work starts, an extractor in a conversation of its
   own reads every requirement source of the task from start to end and writes
   a checklist, one line per requirement, marked HARD or SOFT. `LEDGER=0`
   leaves this out.
2. The review of records. Where the task has the worker review or answer for
   work done by others, a scout lists the records of that work, and each record
   is checked item by item in a conversation that holds the task and that
   record alone. The findings go to the worker as leads to confirm. A task
   that asks for new work only has no such records and skips this. `REVIEW=0`
   leaves it out.
3. The worker. It gets the task, the checklist, the findings, and four tools
   that act in the task container. Each tool call runs there and its result
   goes back to the model, until the model answers without calling a tool.
   view_image renders
   an image file or a PDF page here, whole or a zoomed region, and the picture
   goes to the model as an image; read_file points picture and other binary
   files to it or to a command instead of returning their bytes as text. If
   the endpoint refuses a request that carries pictures, they are taken out
   and the call is made again; after two such refusals view_image tells the
   worker to read the file with code instead.
4. The audit. That answer is not accepted as it stands. The worker is sent back
   to write an audit file with one line per HARD item: the value it reads out
   of the delivered file, and PASS, FAIL or NA. It fixes what fails. The
   harness then reads the audit file itself and counts the HARD items that have
   no line and the lines that still say FAIL; if there are any, the worker gets
   them back by ID, with the PASS lines whose evidence names another file than
   the checklist does. Up to `GATE_ROUNDS` rounds. The audit is off by default
   (`GATE_ROUNDS=0`).
5. Compaction. Each step sends the whole conversation again. Once the worker's
   prompt passes `COMPACT_AT` tokens, the worker writes its notes to a file and
   the conversation restarts from the task, the checklist and the notes.
   Off by default (`COMPACT_AT=0`): a step cost less, but the worker took more
   steps after each restart.
6. Thought signatures. On Gemini each later call pays for every earlier turn's
   reasoning, which comes back with the turn's thought signature. With
   `DROP_SIGNATURES=1` only the newest turn keeps its signature. Off by
   default: the model stopped reasoning.

With the checklist, the review and view_image left out, and compaction and
signature dropping off, this is the `minimal` sample's loop.
"""

import asyncio
import base64
import io
import json
import os
import re
import shlex

import openai
from PIL import Image
import pypdfium2
import taskbridge

MODEL = os.environ["MODEL_NAME"]
# The model's highest reasoning level: max for Claude, GLM, GPT-6 and
# DeepSeek-V4, high for the others (Gemini refuses max). REASONING_EFFORT
# overrides it.
MAX_EFFORT_MODELS = ("claude", "glm", "gpt-6", "deepseek-v4")
EFFORT = os.environ.get("REASONING_EFFORT") or (
    "max" if any(m in MODEL.lower() for m in MAX_EFFORT_MODELS) else "high"
)
WRAP_UP_SEC = 240  # ask for the summary this long before the time limit
WRAP_UP = {
    "role": "user",
    "content": "Time is almost up. Stop and reply with your summary.",
}
# What the extractor and an audit round are told when their time or their
# steps run out.
STEP_OVER = {
    "role": "user",
    "content": (
        "This step is over. Stop and give your final answer now, in the form"
        " the task asks for it."
    ),
}
EXTRACT_OVER = {
    "role": "user",
    "content": (
        "This step is over. Stop and reply now: the number of sources you read"
        " in full, and the path of every source you did not finish."
    ),
}
RESULT_CHARS = 20_000  # a longer tool result loses its middle
# Seconds between retries once the SDK's own quick retries are exhausted.
RETRY_WAITS = (5, 15, 30, 60, 120)
# How endpoints word a 400 saying the conversation no longer fits the context
# window: Claude, OpenAI and vLLM, Gemini, xAI.
CONTEXT_FULL = re.compile(
    r"context.?(length|window)|prompt is too long|maximum prompt length"
    r"|exceed[^.]{0,40}(token|context)",
    re.I,
)
CUT_KEEP = 1000  # characters a tool result keeps once the context is full
# Statuses that say the endpoint refused the request as it was sent. When the
# conversation carries pictures and the refusal is not about the context
# window, the pictures are the one part of the request the harness can take
# out; whether an endpoint takes pictures over Chat Completions cannot be told
# ahead of the call.
REFUSED = (400, 413, 415, 422)
# refusals of a request with pictures after which view_image sends no more
IMAGE_REFUSALS = 2
NO_IMAGE = (
    "[The picture could not be sent to the model: the endpoint refused the"
    " request that carried it. Read the file another way: extract its text,"
    " its tables or its geometry with code.]"
)
# times in a row an empty or cut-off reply gets a "continue" before the run
# stops
MAX_NUDGES = 3
# lower it for a small context window
MAX_OUTPUT_TOKENS = int(os.environ.get("MAX_OUTPUT_TOKENS", "32000"))
# Claude caches a prompt prefix only when marked with cache_control. Each call
# marks the system prompt and the latest message (using 2 of Claude's 4 cache
# breakpoints) so each turn reads the prior conversation from cache. Other
# providers cache automatically without markers.
CACHE_MARK = "claude" in MODEL.lower()
# Gemini returns a thought signature with each model turn and charges every
# later call for it as input tokens, as many as the turn's reasoning took.
# With DROP_SIGNATURES=1 only the newest model turn keeps its signature; the
# older ones go back without. Off by default: Gemini 3.8 Flash then stopped
# reasoning after five or six such turns (see the README).
DROP_SIGNATURES = "gemini" in MODEL.lower() and (
    os.environ.get("DROP_SIGNATURES", "0") != "0"
)

# The tokens one task may take: prompt and completion tokens of every call of
# every role, added up. Past it the step under way is told to stop and answer,
# as at the time limit, and no further record is reviewed. Stage 2 stops a task
# at 100 million tokens; the most a public task took was 59 million. 0 is no
# limit.
TOKEN_BUDGET = int(os.environ.get("TOKEN_BUDGET", "85000000"))
TOKENS_USED = 0  # by all roles of the task so far

# Whether an extractor writes the requirements checklist before the work.
LEDGER = os.environ.get("LEDGER", "1") != "0"
# Audit rounds after the worker's answer. Off by default: on Gemini 3.8 Flash
# four versions of a check before finishing caught no design failure and cost
# as much as the work itself (see the README).
GATE_ROUNDS = int(os.environ.get("GATE_ROUNDS", "0"))
# Tool-calling turns the checklist and one audit round may take. The worker's
# conversation is long by the time of the audit, so every audit turn re-reads
# all of it: the cap bounds the cost.
EXTRACT_STEPS = int(os.environ.get("EXTRACT_STEPS", "60"))
AUDIT_STEPS = int(os.environ.get("AUDIT_STEPS", "60"))
# Turns before its cap at which the extractor is told to write down what it
# has read. On tasks with dozens of small files it read all of them first and
# reached the cap with one to nine sources written.
EXTRACT_WARN = int(os.environ.get("EXTRACT_WARN", "15"))
LIST_DIR = "/tmp/checklist"  # the checklist's files; plain names on purpose
REQS = f"{LIST_DIR}/reqs"  # the extractor's files, one per requirement source
CHECKLIST = f"{LIST_DIR}/checklist.md"  # those files joined
AUDIT_FILE = f"{LIST_DIR}/audit.md"  # the worker's audit, one line per HARD item
EXTRACT_REMIND = (
    f"[{EXTRACT_WARN} tool-calling turns left. Write the requirements of every"
    f" source you have read and not yet written to {REQS} now, one file per"
    " source, before you read anything more.]"
)
CHECKLIST_CHARS = 150_000  # a longer checklist reaches the worker cut short
LOG_CHARS = 18_000  # one log message holds this much of a checklist or audit
IDS_SHOWN = 150  # IDs named when the audit is sent back; the rest are counted
# An item ID as the extractor is asked to write it: a tag, a hyphen, a number.
ITEM_ID = re.compile(r"[A-Za-z][A-Za-z0-9_.]*(?:-[A-Za-z0-9_.]+)*-\d+[a-z]?")
# A file name in a checklist or audit line, told by a common extension so that
# a clause number or a field such as scaffold.bays is not taken for one.
FILE_NAME = re.compile(
    r"[\w.-]*\w\.(?:json|csv|tsv|md|txt|xlsx|xlsm|xls|docx|doc|pdf|pptx|dxf|dwg"
    r"|ifc|xml|zip|yaml|yml|html|py|png|jpg|svg|step|stp|stl|fcstd|idf|geojson"
    r"|kml|shp|sec)\b",
    re.I,
)
# The checklist is written, and an audit round starts, only with this much of
# the task's time left.
GATE_MIN_SEC = int(os.environ.get("GATE_MIN_SEC", "1200"))
SCRATCH = "/tmp/"  # the only place the extractor's write_file may write

# Whether records of work done by others, which the task has the worker review
# or answer for, are checked one at a time in conversations of their own before
# the work starts: a scout lists the records, a reviewer per record checks it
# item by item, and the findings go to the worker as leads. In the worker's own
# long conversation the model read such records and repeated them; asked about
# the same records alone, it named their faults (see the README).
REVIEW = os.environ.get("REVIEW", "1") != "0"
REVIEW_FILES = int(os.environ.get("REVIEW_FILES", "8"))  # records checked at most
SCOUT_STEPS = int(os.environ.get("SCOUT_STEPS", "12"))  # turns to list them
SCOUT_WARN = 4  # turns before that cap at which the scout is reminded to answer
REVIEW_STEPS = int(os.environ.get("REVIEW_STEPS", "20"))  # turns per record
# Turns before that cap at which a reviewer is reminded to answer: one that
# read until the cap gave an empty answer when told to stop.
REVIEW_WARN = int(os.environ.get("REVIEW_WARN", "5"))
REVIEW_DIR = "/tmp/review"
FINDINGS = f"{REVIEW_DIR}/findings.md"  # the reviewers' answers, joined
FINDINGS_CHARS = 60_000  # longer findings reach the worker shortened
VERDICTS = ("DOES NOT COMPLY", "CANNOT TELL", "COMPLIES")  # checked in order
SCOUT_OVER = {
    "role": "user",
    "content": (
        "Your turns are used up. Stop and reply now with the list itself: one"
        " line per record in the format asked, or the single word NONE."
    ),
}
SCOUT_REMIND = (
    f"[{SCOUT_WARN} tool-calling turns left. Reply with the list as soon as"
    " you can tell which files are records.]"
)
REVIEW_OVER = {
    "role": "user",
    "content": (
        "Your turns are used up. Stop and reply now: the line for every item"
        " you have checked so far, in the order and format asked."
    ),
}
REVIEW_REMIND = (
    f"[{REVIEW_WARN} tool-calling turns left. Reply now with the line for every"
    " item you have checked, in the order and format asked; take another turn"
    " only for an item you cannot judge without it.]"
)

# Once a worker call's prompt passes this many tokens, the worker writes notes
# and its conversation restarts from the task and the notes. Every step resends
# the whole conversation, so its cost grows with the square of the steps; on
# Gemini that includes each earlier step's reasoning, which comes back with the
# step's thought signature. 0 never compacts.
COMPACT_AT = int(os.environ.get("COMPACT_AT", "0"))
# no compaction with less of the task's time left
COMPACT_MIN_SEC = int(os.environ.get("COMPACT_MIN_SEC", "600"))
NOTES = "/tmp/work/notes.md"  # the worker's notes
START_MARK = "/tmp/work/.start"  # touched when the task starts
NOTES_STEPS = 3  # tool-calling turns the worker has to write its notes
NOTES_CHARS = 40_000  # longer notes reach the new conversation cut short
FILES_SHOWN = 200  # changed files listed after a compaction

# view_image sends a picture to the model as an image at most this many pixels
# on its longer side. A region is cut out before that, so zooming in on one
# shows it in more detail. PDF pages render at up to VIEW_MAX_SCALE x 72 dpi.
VIEW_SIDE = 2000
VIEW_MIN_SIDE = 1000  # a smaller region of an image file is enlarged to this
VIEW_MAX_SCALE = 8
VIEW_PNG_BYTES = 4 << 20  # a larger PNG goes as a JPEG instead
Image.MAX_IMAGE_PIXELS = 300_000_000  # large scanned sheets are fine
READ_PART = 8 << 20  # a file over the 10 MB one read returns is read in parts
# read_file answers these with a pointer instead of their bytes as text
_LOOK = "look at it with view_image"
BINARY = (
    (b"\x89PNG", "a PNG image", _LOOK),
    (b"\xff\xd8\xff", "a JPEG image", _LOOK),
    (b"GIF8", "a GIF image", _LOOK),
    (b"II*\x00", "a TIFF image", _LOOK),
    (b"MM\x00*", "a TIFF image", _LOOK),
    (b"%PDF-", "a PDF", "extract its text with a command, or " + _LOOK + " page by page"),
    (b"PK\x03\x04", "a ZIP archive (as are .docx, .xlsx and .pptx files)", "read it with a command"),
)

# The evaluator sets OPENAI_BASE_URL and OPENAI_API_KEY for every model.
# The SDK handles quick retries; recover() handles longer backoffs. Because
# calls are non-streaming, a max-effort response can take over 15 minutes
# before any bytes arrive, so the timeout matches the egress proxy's 30-minute
# idle limit.
client = openai.AsyncOpenAI(max_retries=5, timeout=1800)

SYSTEM = """You are an expert engineer working on a task in a Linux container with no internet access. Your tools act \
inside it, and bash starts in {workdir}. Read the task and the files it points to before you start. Compute with \
code, not by hand, unit conversions included. Carry full precision through a chain of calculations: round a value \
only where you report it, never before the next step uses it, and round a limit to its safe side (a maximum down, a \
minimum up). Look at drawings, figures and scanned pages with view_image instead of decoding them in code, and zoom \
into a region to read small text, dimensions and symbols. When the task has you review, confirm or answer for work \
done by others (drawings, schedules, logs, submittals, calculations), check that work yourself against the governing \
code or standard, row by row: each material, type, rating, size, clearance and finish, for where and how it is used. \
Report every item that does not comply, with its basis; a record being on file does not make it compliant. Work only \
from the task's own files; do not search the machine for graders, tests or reference answers. Keep your scripts, \
drafts and test copies under /tmp/work, so that the task's folders hold only its inputs and the deliverables it asks \
for. Write each deliverable exactly where and in the format the task asks, then open it again to check it. A file you \
put into one of the task's applications through a tool (an upload, an attachment) is a deliverable too: save it in \
the task's folder as well, under the name it has in the application. When a check you wrote reports no problem, first \
run it on a copy you broke on purpose and confirm that it reports the fault: a check that cannot fail proves nothing. \
Do not sign for a named person: put no signature, "/s/" mark or seal in someone's name, and leave the signature block \
for that person to complete. When you are done, reply without calling a tool: a short summary of each deliverable, \
where it is, and the key results."""

EXTRACTOR = """You prepare the requirements checklist for an engineering task in a Linux container with no internet \
access. Another engineer does the task from your checklist and is held to it line by line, so it has to be complete \
and exact. Your tools act in the container, and bash starts in {workdir}. Work only from the task's own files; do not \
search the machine for graders, tests or reference answers. Do not create or change any file outside /tmp. You have \
{steps} tool-calling turns in all, and only what is in a file under {reqs} when they run out is kept: write each \
source's file as soon as you have read that source, not at the end.

1. The task text below is the first requirement source: write its requirements to {reqs}/00_task.md before \
anything else, in the line format of step 3. Then list every file under the task's folders with its size. Sort the \
files into requirement sources (the task text, instructions, criteria, specifications, codes, standards, procedures, \
letters, review comments, templates and their notes) and data. Files made during this session, such as scripts, notes \
and an output folder, are neither: leave them alone.
2. Read every requirement source from start to end, the ones the task text names first. Convert PDF, Word and \
spreadsheet files to text first and page through the whole text. Do not rely on head, tail or a keyword search for a \
rule document. Note which documents are superseded or void, and which one governs where two disagree.
3. As soon as you finish a source, write its requirements with write_file to {reqs}/NN_name.md, one file per \
source and one line per requirement:
   ID | where it is stated (clause, section, page or line) | the requirement in one sentence, with its value, limit \
and unit | HARD or SOFT | what in the deliverables shows it
   Make the ID from a short tag for the source and a number, like CRIT-07. HARD means a limit, a required value, or a \
rule worded as must, shall, required, not permitted, at least or at most. Include what is easy to miss: each \
deliverable's path, name, format and required parts; rules that carry no number, such as what must not be changed, \
left out or reordered; conditions that apply only to some items; and what a required register or list of \
requirements has to contain.
4. Reply without calling a tool: the number of sources you read in full, and the path of every source you did not \
finish."""

# The task's own tools (MCP servers), when it has any: offered as functions up
# to MCP_DIRECT_CHARS of JSON in all, else listed by name and reached through
# mcp_find and mcp_call. From the kit's custom-openai sample.
# A task tool may take a whole file as one argument (an upload). The model
# cannot type a file out, so it names the file and the harness fills it in.
FROM_FILE = re.compile(r"@(base64|text):(.+)", re.S)
FROM_FILE_NOTE = (
    " A string parameter may be written as `@base64:<path>` or `@text:<path>`:"
    " the harness sends that local file's content in its place"
    " (base64-encoded, or as text), so a file never has to be typed out as an"
    " argument."
)

MCP_DIRECT_CHARS = 40_000
MAX_TOOLS = 128  # functions one request may offer
MCP_DIRECT = """

The task also offers its own tools for its project applications (the functions named <server>__<tool>). Some inputs \
may be only there, and the task may ask for something to be done in an application. Reach an application only \
through these tools; do not connect to its database or its service yourself.""" + FROM_FILE_NOTE
MCP_CATALOG = """

The task also offers its own tools for its project applications, listed below by server. Some inputs may be only \
there, and the task may ask for something to be done in an application. Call mcp_find to see a tool's parameters, \
then mcp_call to run it. Reach an application only through these tools; do not connect to its database or its \
service yourself.{from_file}
{catalog}"""
MCP_READ_ONLY = """ Read requirement sources in the task's applications too, through these tools, but do not create \
or change anything there."""

NOTES_ASK = """The conversation has grown long, and every step sends all of it again, so the harness will now clear \
it. You will keep the system prompt, the task (with the checklist, if there is one) and your notes, and nothing else. \
Your files stay as they are.

In this step, write your working notes to {notes} with write_file, replacing any earlier version. Write them so that \
you can carry on from them alone:
- each deliverable: its path, what is done, and what is still provisional or missing
- your scripts: their paths, what each one does and how to run it, so that you run or edit them instead of writing \
them again
- every fact from the sources that you still need: the value with its unit and where it is stated (file, and clause, \
page, sheet or line), including requirements you have already met
- the decisions you made and why, and what you tried that did not work
- what you will do next, in order

Do not call any other tool in this step."""

COMPACTED = """

## Your notes

The conversation was cleared here to save cost. Just before, you wrote the notes below to {notes}. Your files are as \
you left them. Carry on from where the notes leave off; read a source again only for something the notes do not have.

Files created or changed since the task started:
{files}

{text}"""

LEDGER_NOTE = """

## Requirements checklist

An assistant has read the task's requirement sources and listed what they require, one line per requirement:
ID | where it is stated | the requirement | HARD or SOFT | what in the deliverables shows it
The list is also in {path}. It is a working aid for you, not a deliverable: it can be incomplete or wrong in places, \
and the sources govern, so read the sources as well. Design so that every HARD item that applies is met.

Do not copy the checklist, its IDs or its wording into a deliverable. Where the task asks for a register or a list of \
requirements, follow the task's own definition of it: which requirements belong in it, its columns, its IDs, and how \
a document, clause and value are cited. Fill each row from the source document itself, with the governing value and \
the items it applies to, as the task asks. Use the checklist only to find requirements you would otherwise miss, \
including rules that carry no number, and add those that the task's definition covers.

{checklist}"""

SCOUT = """You prepare a review for an engineering task in a Linux container with no internet access. Your tools act \
in the container, and bash starts in {workdir}. Work only from the task's own files; do not search the machine for \
graders, tests or reference answers. Do not create or change any file outside /tmp. You have {steps} tool-calling \
turns in all and need only a few of them.

Some tasks have the engineer review, verify, accept, confirm or answer for work done by others: an installation, a \
submittal, a calculation, a design, a test, an analysis or its set-up. That work is on file as records, such as \
schedules, drawings, logs, reports, calculation sheets, settings and input files. You find those records, so that \
each one can be checked on its own before the engineer starts. You do not check them, and you do not work out any \
part of the task's answer.

1. Read the task text below. If it only has the engineer produce a new design, calculation or document from given \
inputs, and nobody else's work is to be judged, reply with the single word NONE.
2. Otherwise list the files under the task's folders with their sizes. To know what a file is, its name and its \
first lines, its headings or its sheet names are enough: do not read files in full.
3. Reply without calling a tool. The reply is the list and nothing else, one line per record, the most consequential \
first, at most {files} lines:
   path (several paths separated by commas when small files form one record) | what the record is and whose work it \
documents | the code, standard, specification or approved document it has to comply with, and its path if it is a \
file of the task
   Leave out the rules themselves (codes, standards, specifications, criteria, procedures, instructions): a record is \
checked against them, they are not records. Leave out data the engineer is to design from, and files made during \
this session."""

REVIEWER = """You are an expert engineer checking one record of work done by others, in a Linux container with no \
internet access. Your tools act in the container, and bash starts in {workdir}. Work only from the task's own files; \
do not search the machine for graders, tests or reference answers. Do not create or change any file outside /tmp. \
You have {steps} tool-calling turns; after them you must answer from what you have.

Another engineer will do the task below. You do not do the task. You check the record named under "Record to check" \
against what governs it, so that nothing wrong in it is taken over unexamined. A record being on file, signed or \
marked approved does not make it compliant.

1. Read the record from start to end: every row, entry, note and setting. Convert PDF, Word and spreadsheet files to \
text first; look at drawings and scanned pages with view_image.
2. For what governs it, open and read the documents the task provides, where they apply. For a published code or \
standard that the task names but does not provide, use what you know of its requirements, and name the article. \
Where a value in the record is said to come from another file of the task, open that file and see whether it does.
3. Go through the record item by item. For each row, entry or setting, work out which requirement applies to it as \
it is used here (its material, type, rating, size, location and conditions of use, method, convention, unit, and \
where its value comes from) and whether the record meets it.
4. Reply without calling a tool, one line per item, in this order: every DOES NOT COMPLY first, then every CANNOT \
TELL, then every COMPLIES:
   item (the row, tag, line or setting, as the record names it) | the requirement and where it is stated (article, \
clause or page) | what the record shows | COMPLIES, DOES NOT COMPLY or CANNOT TELL | the reason in one sentence
   Write DOES NOT COMPLY only when you can name the requirement and the value that breaks it. Write CANNOT TELL when \
the record and the task's files do not let you decide, and say what is missing. Do not leave an item out because it \
complies: the engineer needs to know what was checked."""

MCP_LOOK_ONLY = """ A record, or what governs it, may be in the task's applications: read there through these tools, \
but do not create or change anything there."""

REVIEW_NOTE = """

## Check of the records under review

The task has you review or answer for work done by others. Before you started, each record of that work was checked \
on its own, item by item, against what governs it. The findings are below and in {path}, one line per item:
item | the requirement and where it is stated | what the record shows | COMPLIES, DOES NOT COMPLY or CANNOT TELL | \
the reason
They are leads, not conclusions, and some will be wrong. For every DOES NOT COMPLY and CANNOT TELL line, open the \
record and the governing text and decide for yourself. A finding that holds belongs in your deliverable: the item, \
the requirement it does not meet, and what follows from it for the answer the task asks for. State it as a \
non-compliance and say what has to be done about it; do not soften it into advice that the other party verify or \
confirm the point. Do not report the work as compliant on a point where a finding holds. A finding that does not \
hold, leave out. The check can also have missed things, so it does not replace your own review.

{findings}"""

AUDIT = """Your answer is not accepted yet. First audit the delivered files against the requirements checklist in \
{checklist}.

Write {audit} with one line for every HARD item of the checklist:
ID | PASS, FAIL or NA | the value or text you read out of the delivered file for this item, and the file

- Read each delivered value out of the final files with a command now. Do not fill a line from memory or from a check \
you ran earlier. Write scripts that cover many items in one run.
- Take the evidence from the file the checklist names for the item. A row in a register or a sentence in a note shows \
that a rule is listed; it does not show that the design meets it.
- For an item that limits a quantity, write the limit and the delivered quantity side by side, each with its unit, \
and count everything the rule says to count.
- NA is only for an item that cannot apply to these deliverables; say why in the third field.
- An item about what a register or list has to contain is PASS only if the delivered register holds it.

Then fix every FAIL in the design or the document itself, regenerate each deliverable it affects so that the files \
agree with each other, and correct the audit line from the regenerated file. Go on until no line says FAIL.

Check these as well, and fix what you find: each deliverable is at the path and in the format the task asks, and is \
the final version; no template default, blank or bracketed option is left in a document; no problem you wrote down is \
left unfixed in the design; no chosen value sits at the edge of the range you searched where the sources allow a \
wider range.

Then give your final answer again without calling a tool, in the form the task asks for it."""

AUDIT_FREE = """Your answer is not accepted yet. First audit the delivered files against the task and its sources.

Write {audit} with one line for every hard requirement, meaning a limit, a required value, or a rule worded as must, \
shall, required, not permitted, at least or at most. Go through the task and each rule document clause by clause to \
list them, and include the rules that carry no number:
a short ID | PASS, FAIL or NA | the requirement and where it is stated | the value or text you read out of the \
delivered file for it, and the file

- Read each delivered value out of the final files with a command now. Do not fill a line from memory or from a check \
you ran earlier. Write scripts that cover many requirements in one run.
- A requirement about what a register or list has to contain is PASS only if the delivered register holds it.

Then fix every FAIL in the design or the document itself, regenerate each deliverable it affects so that the files \
agree with each other, and correct the audit line from the regenerated file. Go on until no line says FAIL.

Check these as well, and fix what you find: each deliverable is at the path and in the format the task asks, and is \
the final version; no template default, blank or bracketed option is left in a document; no problem you wrote down is \
left unfixed in the design; no chosen value sits at the edge of the range you searched where the sources allow a \
wider range.

Then give your final answer again without calling a tool, in the form the task asks for it."""

AUDIT_MORE = """The audit is not finished. I read {audit} and compared it with the checklist.

{findings}

Complete the missing lines the same way, reading each delivered value out of the final files with a command, and fix \
every FAIL in the design or the document itself, then correct its line. Then give your final \
answer again without calling a tool, in the form the task asks for it."""


def tool(name, description, **params):
  """Builds an OpenAI function-tool definition dictionary.

  Args:
    name: Tool function name.
    description: Human-readable tool description.
    **params: Parameter names mapped to their JSON Schema type strings.

  Returns:
    An OpenAI function-tool specification dictionary.
  """
  return {
      "type": "function",
      "function": {
          "name": name,
          "description": description,
          "parameters": {
              "type": "object",
              "properties": {k: {"type": v} for k, v in params.items()},
              "required": list(params),
          },
      },
  }


TOOLS = [
    tool(
        "bash",
        "Run a bash command (120 s limit) and return its exit code and output.",
        command="string",
    ),
    tool("read_file", "Read a text file.", path="string"),
    tool(
        "write_file",
        "Create or overwrite a file; parent folders are created.",
        path="string",
        content="string",
    ),
    {
        "type": "function",
        "function": {
            "name": "view_image",
            "description": (
                "Look at a picture: an image file (PNG, JPEG, TIFF, GIF, BMP,"
                " WebP) or one page of a PDF, such as a drawing, a figure or a"
                " scanned page. You see the picture itself. To read small"
                " text, dimensions or symbols, ask for a region: the part"
                " between two corners given as fractions of the picture's"
                " width and height, measured from its top left corner."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "page": {
                        "type": "integer",
                        "description": "PDF page or image frame, from 1",
                    },
                    "region": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": (
                            "[left, top, right, bottom], each from 0 to 1;"
                            " leave it out for the whole picture"
                        ),
                    },
                },
                "required": ["path"],
            },
        },
    },
]


MCP_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "mcp_find",
            "description": (
                "Show the description and parameters of the task's own tools"
                " that match a query."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "A tool name, or words for what you need",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "mcp_call",
            "description": (
                "Run one of the task's own tools. `arguments` is a JSON object"
                " with its parameters, as mcp_find shows them." + FROM_FILE_NOTE
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "tool": {"type": "string", "description": "Its listed name"},
                    "arguments": {
                        "type": "string",
                        "description": "The parameters as a JSON object",
                    },
                },
                "required": ["tool", "arguments"],
            },
        },
    },
]


class MCPServer(taskbridge.MCPClient):
  """One of the task's MCP servers and the tools it lists."""

  def __init__(self, session, spec):
    super().__init__(session, spec["url"], client="pleharness")
    self.name = spec["name"]
    self.tools = []

  async def start(self):
    """Opens the MCP session and fetches the server's tool list."""
    await self.initialize()
    self.tools = await self.list_tools()

  async def call(self, name, arguments):
    """Calls tool `name` and returns its result as text.

    Args:
      name: The tool's name on this server.
      arguments: Its input arguments.

    Returns:
      The result's text parts, prefixed with `error: ` if it reports one.
    """
    result = await self.call_tool(name, arguments)
    parts = []
    content = result.get("content")
    for item in content if isinstance(content, list) else []:
      kind = item.get("type") if isinstance(item, dict) else None
      if kind == "text":
        parts.append(str(item.get("text", "")))
      elif kind in ("resource", "resource_link"):
        parts.append(json.dumps(item)[:RESULT_CHARS])
      else:
        parts.append(f"[{kind or 'unknown'} content not shown]")
    if not parts and result.get("structuredContent") is not None:
      parts.append(json.dumps(result["structuredContent"]))
    text = "\n".join(parts) or "(no content)"
    return f"error: {text}" if result.get("isError") else text


async def connect_mcp(session):
  """Connects to the task's MCP servers and sets the tools its roles get.

  Sets `session.mcp` (function name to server and tool) and `session.tools`.
  A small tool set is offered as functions; a larger one is listed by name in
  the system prompt and reached through mcp_find and mcp_call.

  Args:
    session: Active `taskbridge.Session` for the task.

  Returns:
    The system-prompt section on the task's own tools, or `""`.
  """
  session.mcp, session.tools = {}, list(TOOLS)
  for spec in session.mcp_servers:
    server = MCPServer(session, spec)
    try:
      await server.start()
    except (taskbridge.TaskError, RuntimeError, ValueError) as exc:
      await session.log(f"MCP server {server.name} unavailable: {exc}")
      continue
    for t in server.tools:
      name = re.sub(r"[^A-Za-z0-9_-]", "_", f"{server.name}__{t['name']}")[:60]
      base, n = name, 1
      while name in session.mcp:
        n += 1
        name = f"{base}_{n}"
      session.mcp[name] = (server, t)
    await session.log(f"MCP server {server.name}: {len(server.tools)} tools")
  if not session.mcp:
    return ""
  functions = [
      {
          "type": "function",
          "function": {
              "name": name,
              "description": (t.get("description") or t["name"])[:1024],
              "parameters": {
                  k: v
                  for k, v in (t.get("inputSchema") or {}).items()
                  if k != "$schema"
              }
              or {"type": "object", "properties": {}},
          },
      }
      for name, (_, t) in session.mcp.items()
  ]
  if (
      len(json.dumps(functions)) <= MCP_DIRECT_CHARS
      and len(TOOLS) + len(functions) <= MAX_TOOLS
  ):
    session.tools += functions
    return MCP_DIRECT
  session.tools += MCP_TOOLS
  servers = {}
  for name, (server, _) in session.mcp.items():
    servers.setdefault(server.name, []).append(name)
  return MCP_CATALOG.format(from_file=FROM_FILE_NOTE, 
      catalog="\n".join(f"{s}: {', '.join(n)}" for s, n in servers.items())
  )


def find_mcp(session, query):
  """Describes the task's own tools that best match `query`.

  Args:
    session: Active `taskbridge.Session` with `session.mcp` set.
    query: A tool name or words for what is needed.

  Returns:
    The matching tools' descriptions and parameter schemas.
  """
  words = [w for w in re.split(r"[^a-z0-9]+", query.lower()) if w]

  def score(item):
    name, (_, t) = item
    text = f"{name} {t.get('description') or ''}".lower()
    return (
        (query == name) * 100
        + sum(w in name.lower() for w in words) * 3
        + sum(w in text for w in words)
    )

  best = [
      item
      for item in sorted(session.mcp.items(), key=score, reverse=True)[:8]
      if score(item) > 0
  ]
  if not best:
    return f"no tool matches {query!r}; the names are in the system prompt"
  found = [
      f"{name}: {(t.get('description') or '')[:400]}\nparameters:"
      f" {json.dumps(t.get('inputSchema') or {})}"
      for name, (_, t) in best
  ]
  while len(found) > 1 and len("\n\n".join(found)) > RESULT_CHARS:
    found.pop()
  return "\n\n".join(found)


async def run_mcp(session, name, args):
  """Runs mcp_find, mcp_call or one of the task's tools offered directly.

  Args:
    session: Active `taskbridge.Session` with `session.mcp` set.
    name: The function the model called.
    args: Its arguments.

  Returns:
    The clipped result or error text.
  """
  if name == "mcp_find":
    return find_mcp(session, str(args.get("query", "")))
  if name == "mcp_call":
    name = str(args.get("tool", ""))
    if name not in session.mcp:
      return f"error: there is no tool named {name!r}; use mcp_find"
    args = args.get("arguments") or {}
    if isinstance(args, str):
      args = json.loads(args or "{}")
  server, t = session.mcp[name]
  try:
    return clip(await server.call(t["name"], await from_files(session, args)))
  except (taskbridge.MCPError, taskbridge.TaskError, RuntimeError) as exc:
    return f"error: {type(exc).__name__}: {exc}"


def clip(text):
  """Truncates `text` in the middle if it exceeds `RESULT_CHARS` characters.

  Args:
    text: Tool output string to clip.

  Returns:
    The original string if within `RESULT_CHARS`, or a middle-truncated string.
  """
  if len(text) <= RESULT_CHARS:
    return text
  half = RESULT_CHARS // 2
  return (
      f"{text[:half]}\n[... {len(text) - RESULT_CHARS} characters cut"
      f" ...]\n{text[-half:]}"
  )


def marked(messages):
  """Returns the messages a model call sends.

  For Claude, this is a copy whose system prompt and newest message carry
  `cache_control`. The stored conversation stays as it is, so each turn marks
  its own newest message.

  Args:
    messages: The conversation so far, in OpenAI chat format.

  Returns:
    `messages` itself for other models, or the marked copy for Claude.
  """
  if not CACHE_MARK:
    return messages
  out = list(messages)
  for i in {0, len(out) - 1}:
    m, content = out[i], out[i].get("content")
    if isinstance(content, str) and content:
      out[i] = {
          **m,
          "content": [{
              "type": "text",
              "text": content,
              "cache_control": {"type": "ephemeral"},
          }],
      }
    elif isinstance(content, list) and content:
      # a message of several parts (the pictures of view_image): the marker
      # goes on its last part; on the message itself it is not passed on
      out[i] = {
          **m,
          "content": [
              *content[:-1],
              {**content[-1], "cache_control": {"type": "ephemeral"}},
          ],
      }
    else:
      out[i] = {**m, "cache_control": {"type": "ephemeral"}}
  return out


def drop_signatures(messages):
  """Takes the thought signature off every model turn but the newest.

  The endpoint puts a Gemini signature in the turn's and each tool call's
  `provider_specific_fields`, and into the tool call's ID as well, so an older
  call gets a new ID and its tool result follows it. Each call changes only the
  turn that was newest on the call before, so the prompt up to that turn stays
  the same and the endpoint's cache still covers it.

  Args:
    messages: The conversation, changed in place.
  """
  newest = max(
      (n for n, m in enumerate(messages) if m["role"] == "assistant"),
      default=0,
  )
  renamed = {}
  for n, m in enumerate(messages):
    if m["role"] == "assistant" and n < newest:
      for key in (
          "provider_specific_fields", "reasoning_content", "thinking_blocks"
      ):
        m.pop(key, None)
      for i, call in enumerate(m.get("tool_calls") or ()):
        call.pop("provider_specific_fields", None)
        if not call["id"].startswith("old_"):
          new = f"old_{n}_{i}"
          renamed[call["id"]] = new
          call["id"] = new
    elif m["role"] == "tool" and m.get("tool_call_id") in renamed:
      m["tool_call_id"] = renamed[m["tool_call_id"]]


async def read_bytes(session, path):
  """Reads a whole file from the task container, in parts if it is large.

  Args:
    session: Active `taskbridge.Session` for the task.
    path: File path inside the task container.

  Returns:
    The file's bytes.
  """
  result = await session.read_result(path)
  if not result.get("ok"):
    raise taskbridge.TaskError(result.get("error"))
  if not result.get("truncated"):
    return base64.b64decode(result["content_b64"])
  part, parts = "/tmp/.view_part", []
  for start in range(0, int(result["size"]), READ_PART):
    await session.exec(
        f"dd if={shlex.quote(path)} of={part} bs=1M skip={start >> 20}"
        f" count={READ_PART >> 20} status=none"
    )
    parts.append(await session.read_file(part))
  await session.exec(f"rm -f {part}")
  return b"".join(parts)


def picture(data, page, box):
  """Renders one page or frame of a picture file, cut to `box`.

  Args:
    data: The bytes of a PDF or an image file.
    page: The PDF page or image frame, from 1.
    box: (left, top, right, bottom) as fractions of the width and height.

  Returns:
    The rendered `PIL.Image` in RGB, and a description of the whole page.
  """
  x0, y0, x1, y1 = box
  if data[:5] == b"%PDF-":
    pdf = pypdfium2.PdfDocument(data)
    if not 1 <= page <= len(pdf):
      raise ValueError(f"the PDF has pages 1 to {len(pdf)}")
    sheet = pdf[page - 1]
    w, h = sheet.get_size()  # points
    scale = min(VIEW_MAX_SCALE, VIEW_SIDE / max((x1 - x0) * w, (y1 - y0) * h))
    img = sheet.render(
        scale=scale,
        crop=(x0 * w, (1 - y1) * h, (1 - x1) * w, y0 * h),
        fill_color=(255, 255, 255, 255),
    ).to_pil()
    whole = f"page {page} of {len(pdf)}, {w:.0f} x {h:.0f} pt"
  else:
    img = Image.open(io.BytesIO(data))
    frames = getattr(img, "n_frames", 1)
    if not 1 <= page <= frames:
      raise ValueError(f"the image has frames 1 to {frames}")
    img.seek(page - 1)
    w, h = img.size
    img = img.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))
    img.thumbnail((VIEW_SIDE, VIEW_SIDE))
    grow = min(VIEW_MAX_SCALE / 2, VIEW_MIN_SIDE / max(img.size))
    if grow > 1:  # a small region is enlarged, so its text is not tiny
      img = img.resize(
          (round(img.width * grow), round(img.height * grow)), Image.LANCZOS
      )
    whole = f"{w} x {h} px" + (f", frame {page} of {frames}" if frames > 1 else "")
  if img.mode != "RGB":
    rgba = img.convert("RGBA")
    img = Image.new("RGB", rgba.size, "white")
    img.paste(rgba, mask=rgba.getchannel("A"))
  return img, whole


async def view_image(session, args):
  """Runs a `view_image` call.

  Args:
    session: Active `taskbridge.Session` for the task.
    args: The call's arguments: `path`, and optionally `page` and `region`.

  Returns:
    The tool result text, and the image as a Chat Completions content part.
  """
  path = str(args["path"])
  page = int(args.get("page") or 1)
  box = tuple(min(1.0, max(0.0, float(v))) for v in args.get("region") or (0, 0, 1, 1))
  if len(box) != 4 or box[2] - box[0] < 0.005 or box[3] - box[1] < 0.005:
    raise ValueError("region takes [left, top, right, bottom], left < right and top < bottom")
  data = await read_bytes(session, path)
  img, whole = await asyncio.to_thread(picture, data, page, box)
  out = io.BytesIO()
  img.save(out, "PNG", optimize=True)
  kind = "png"
  if out.tell() > VIEW_PNG_BYTES:
    out = io.BytesIO()
    img.save(out, "JPEG", quality=90)
    kind = "jpeg"
  url = f"data:image/{kind};base64,{base64.b64encode(out.getvalue()).decode()}"
  region = "the whole picture" if box == (0, 0, 1, 1) else "region [{:g}, {:g}, {:g}, {:g}]".format(*box)
  text = (
      f"{path}: {whole}; {region}, shown at {img.width} x {img.height} px. The"
      " picture is in the next message."
  )
  return text, {"type": "image_url", "image_url": {"url": url}}


async def from_files(session, value):
  """Fills in the arguments of a task tool that name a local file.

  Args:
    session: Active `taskbridge.Session` for the task.
    value: The arguments, or a part of them.

  Returns:
    The same, with each `@base64:<path>` or `@text:<path>` string replaced by
    that file's content.
  """
  if isinstance(value, str):
    found = FROM_FILE.fullmatch(value.strip())
    if not found:
      return value
    data = await read_bytes(
        session, os.path.join(session.workdir, found.group(2).strip())
    )
    if found.group(1) == "base64":
      return base64.b64encode(data).decode()
    return data.decode("utf-8", "replace")
  if isinstance(value, list):
    return [await from_files(session, v) for v in value]
  if isinstance(value, dict):
    return {k: await from_files(session, v) for k, v in value.items()}
  return value


async def run_tool(session, fn, scratch_only=False):
  """Executes a single tool call in the task container and returns its output.

  Rewrites `fn["arguments"]` as canonical JSON (or `"{}"` if invalid) so the
  conversation history remains valid for strict endpoints. Any tool failure is
  returned as an error string for the model.

  Args:
    session: Active `taskbridge.Session` connected to the task container.
    fn: Function-call dictionary containing `name` and `arguments`.
    scratch_only: Whether `write_file` is refused outside `SCRATCH`, as it is
      for the extractor.

  Returns:
    The clipped tool output or error string to send back to the model; for
    `view_image`, that text and the image's content part.
  """
  name = fn["name"]
  try:
    args = json.loads(fn["arguments"] or "{}")
    if not isinstance(args, dict):
      raise TypeError("not a JSON object")
    fn["arguments"] = json.dumps(args, allow_nan=False)
  except (TypeError, ValueError) as exc:
    fn["arguments"] = "{}"
    return (
        f"error: the arguments are not a JSON object ({exc}); send the call"
        " again"
    )
  try:
    if name == "bash":
      result = await session.exec(args["command"])
      return clip(f"exit code {result['exit_code']}\n{result['output']}")
    if name == "read_file":
      data = await session.read_file(args["path"])
      for magic, kind, use in BINARY:
        if data.startswith(magic):
          return (
              f"error: {args['path']} is {kind} ({len(data)} bytes), not text;"
              f" {use}"
          )
      return clip(data.decode("utf-8", "replace"))
    if name == "write_file":
      path = os.path.normpath(str(args["path"]))
      if scratch_only and not path.startswith(SCRATCH):
        return (
            f"error: you may write only under {SCRATCH}; leave the task's"
            " files as they are"
        )
      return (
          f"wrote {await session.write_file(args['path'], args['content'])}"
          f" bytes to {args['path']}"
      )
    if name == "view_image":
      if getattr(session, "image_refusals", 0) >= IMAGE_REFUSALS:
        return (
            "error: the model endpoint refuses requests that carry a picture,"
            " so view_image is off for the rest of this run; read"
            f" {args.get('path')} another way: extract its text, its tables or"
            " its geometry with code"
        )
      try:
        return await view_image(session, args)
      except (taskbridge.TaskError, KeyError):
        raise
      except Exception as exc:  # an unreadable picture, from any library
        return f"error: {type(exc).__name__}: {exc}"
    if name in ("mcp_find", "mcp_call") or name in getattr(session, "mcp", {}):
      return await run_mcp(session, name, args)
    return f"error: there is no tool named {name}"
  # ValueError: content with an unpaired surrogate
  except (taskbridge.TaskError, KeyError, ValueError) as exc:
    return f"error: {type(exc).__name__}: {exc}"


async def recover(session, messages, exc, waits, until):
  """Handles a failed model call and returns whether to retry.

  On a 400 context-overflow error, shortens the oldest tool results. On another
  refusal of the request while the conversation carries pictures, takes the
  pictures out. On a rate limit, server error, or connection drop, sleeps for
  the next interval in `RETRY_WAITS` (capped at the wrap-up deadline). Errors
  are logged rather than added to the conversation.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: The conversation, shortened in place when the context is full.
    exc: The `openai.APIError` the call raised.
    waits: Iterator over the remaining intervals in `RETRY_WAITS`.
    until: Seconds before the time limit at which the wrap-up starts.

  Returns:
    `True` to retry the call, `False` to re-raise.
  """
  status = getattr(exc, "status_code", None)  # None: no HTTP answer
  if status == 400 and CONTEXT_FULL.search(str(exc)):
    return await shorten(session, messages)
  if status in REFUSED and await drop_images(session, messages, exc):
    return True
  wait = next(waits, None)
  if wait is None or not (
      status is None or status in (408, 409, 429) or status >= 500
  ):
    return False
  left = session.time_left()
  if left is not None and left > until:
    wait = min(wait, left - until)
  await session.log(
      f"model call failed ({str(exc)[:200]}); again in {wait:.0f} s"
  )
  await asyncio.sleep(wait)
  return True


async def drop_images(session, messages, exc):
  """Takes every picture out of the conversation after a refused request.

  A refused request is not sent again as it was. The pictures from view_image
  are replaced by a line that says so and points to reading the file with
  code, and the count of such refusals on `session` goes up; at
  `IMAGE_REFUSALS` view_image stops sending pictures. A second refusal in a
  row finds no picture left, so the error is raised as before.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: The conversation, modified in place.
    exc: The `openai.APIError` the call raised, for the log.

  Returns:
    Whether any picture was taken out.
  """
  found = 0
  for m in messages:
    if m["role"] != "user" or not isinstance(m["content"], list):
      continue
    here = sum(1 for part in m["content"] if part.get("type") == "image_url")
    if here:
      found += here
      m["content"] = NO_IMAGE
  if not found:
    return False
  session.image_refusals = getattr(session, "image_refusals", 0) + 1
  await session.log(
      f"request refused ({str(exc)[:200]}); took {found} picture(s) out of the"
      f" conversation, refusal {session.image_refusals} of {IMAGE_REFUSALS}"
      " before view_image stops sending them"
  )
  return True


async def shorten(session, messages):
  """Truncates the older half of long tool results to `CUT_KEEP` characters.

  Repeated calls truncate progressively newer results. Claude's thinking blocks
  are kept intact because each block's signature is self-contained and Claude
  rejects tool loops if the latest assistant turn loses its thinking block.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: The conversation, modified in place.

  Returns:
    Whether any tool result was truncated.
  """
  long = [
      n
      for n, m in enumerate(messages)
      if m["role"] == "tool" and len(m["content"]) > 2 * CUT_KEEP
  ]
  if not long:
    return False
  cut = long[: max(1, len(long) // 2)]
  for n in cut:
    messages[n]["content"] = (
        messages[n]["content"][:CUT_KEEP]
        + "\n[... cut to save context; run the tool again if needed]"
    )
  await session.log(f"context full: cut {len(cut)} old tool results")
  return True


async def compact(session, messages, brief, tokens):
  """Restarts the conversation from the task, the notes and the changed files.

  The new conversation has no earlier model turn, so no thought signature or
  tool call has to be sent back. The task message is rebuilt from `brief`, the
  task as the role first got it, so later compactions do not stack notes.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: The conversation, replaced in place.
    brief: The role's first user message.
    tokens: The prompt size that set off the compaction, for the log.
  """
  text = await read_text(session, NOTES)
  if len(text) > NOTES_CHARS:
    text = f"{text[:NOTES_CHARS]}\n[... cut here; the whole file is {NOTES}]"
  try:
    found = await session.exec(
        f"find {session.workdir} /tmp -type f -newer {START_MARK}"
        f" -not -path '*/__pycache__/*' -not -path '{LIST_DIR}/*'"
        f" -not -path '{REVIEW_DIR}/*'"
        f" -not -path '{NOTES}' 2>/dev/null | sort | head -n {FILES_SHOWN}"
    )
    files = found["output"].strip()
  except taskbridge.TaskError:
    files = ""
  cleared = len(messages)
  messages[1:] = [{
      "role": "user",
      "content": brief
      + COMPACTED.format(notes=NOTES, files=files or "(none found)", text=text),
  }]
  await session.log(
      f"compact: at {tokens} prompt tokens, {cleared} messages cleared; notes"
      f" {len(text)} characters, {len(files.splitlines())} changed files listed"
  )
  await log_long(session, "notes", text, prefix="compact")


def conversation(system, session, prompt, extra="", **fields):
  """Creates the initial `[system, user]` message list for a role.

  Args:
    system: System prompt template containing `{workdir}`.
    session: Active `taskbridge.Session` providing `workdir`.
    prompt: Initial user message content.
    extra: Text added to the system prompt as it is, such as the section on
      the task's own tools.
    **fields: Values for the template's other placeholders.

  Returns:
    A two-element list of OpenAI chat message dictionaries.
  """
  return [
      {
          "role": "system",
          "content": system.format(workdir=session.workdir, **fields) + extra,
      },
      {"role": "user", "content": prompt},
  ]


async def agent(
    session,
    messages,
    until,
    stop=WRAP_UP,
    final=False,
    max_steps=None,
    scratch_only=False,
    compact_at=0,
    remind=None,
):
  """Runs the tool-calling loop on `messages` until the model answers.

  The model is told to stop and answer once fewer than `until` seconds remain
  on the task clock, or once it has taken `max_steps` tool-calling turns. Its
  answer is appended to `messages`, so a later request continues from it.
  With `remind`, a pair of a turn count and a text, the text is added to the
  tool result of the turn that leaves that many turns before `max_steps`.

  Once a call's prompt passes `compact_at` tokens, the model is asked to write
  its notes to `NOTES`; when the file has changed, `compact()` restarts the
  conversation from the first user message and the notes. The next request
  waits until the prompt has grown by half of `compact_at` from where it
  restarted, so notes longer than that cannot set off one compaction after
  another. If no new notes come within `NOTES_STEPS` turns, the conversation
  stays and the next request waits for another half of `compact_at`.

  Args:
    session: Active `taskbridge.Session` for the task.
    messages: Mutable conversation history list.
    until: Remaining task time (in seconds) at which this step wraps up.
    stop: The message that asks the model to stop and answer.
    final: Whether each non-empty response becomes `session.final_message`.
    max_steps: Tool-calling turns this step may take, or `None` for no cap.
    scratch_only: Whether `write_file` is limited to `SCRATCH`.
    compact_at: Prompt tokens that set off a compaction; 0 never compacts.
    remind: `(turns_left, text)` for a reminder before the step cap, or `None`.

  Returns:
    The answer this step ended with, or `""` if it gave none.
  """
  global TOKENS_USED
  # head: the start of an answer cut off at the output limit
  nudges, head, waits, steps = 0, "", iter(RETRY_WAITS), 0
  # asked: the step count when notes were asked for, or None; rebase: whether
  # the next prompt is the first after a compaction
  brief, tokens, next_at, asked, notes_before, rebase = (
      messages[1]["content"], 0, compact_at, None, "", False
  )
  while True:
    left = session.time_left()  # None when the task has no time limit
    out_of_time = left is not None and left < until
    spent = 0 < TOKEN_BUDGET <= TOKENS_USED
    wrap_up = (
        out_of_time or spent or (max_steps is not None and steps >= max_steps)
    )
    if wrap_up and messages[-1:] != [stop]:  # asked once, also on a retry
      if spent:
        await session.log(
            f"budget: {TOKENS_USED} tokens used, the limit is {TOKEN_BUDGET};"
            " this step wraps up"
        )
      messages.append(dict(stop))
    # A call still running when the time-based wrap-up starts is stopped. The
    # answer to a wrap-up gets the rest of this step's time, and at least
    # WRAP_UP_SEC of what the task has left.
    if left is None:
      timeout = None
    elif wrap_up:
      timeout = max(min(left, WRAP_UP_SEC), left - until)
    else:
      timeout = left - until
    if DROP_SIGNATURES:
      drop_signatures(messages)
    try:
      reply = await asyncio.wait_for(
          client.chat.completions.create(
              model=MODEL,
              messages=marked(messages),
              tools=getattr(session, "tools", TOOLS),
              tool_choice="none" if wrap_up else "auto",
              reasoning_effort=EFFORT,
              max_completion_tokens=MAX_OUTPUT_TOKENS,
          ),
          timeout,
      )
    except asyncio.TimeoutError:
      if wrap_up:
        return head
      continue
    except openai.APIError as exc:
      if await recover(session, messages, exc, waits, until):
        continue
      raise
    waits = iter(RETRY_WAITS)
    if reply.usage:
      TOKENS_USED += (reply.usage.prompt_tokens or 0) + (
          reply.usage.completion_tokens or 0
      )
      tokens = reply.usage.prompt_tokens or tokens
      if rebase:  # the next compaction waits for the prompt to grow again
        next_at, rebase = max(compact_at, tokens + compact_at // 2), False
      details = getattr(reply.usage, "prompt_tokens_details", None)
      await session.usage(
          MODEL,
          reply.usage.prompt_tokens,
          reply.usage.completion_tokens,
          getattr(details, "cached_tokens", 0) or 0,
      )
    message, cut = (
        reply.choices[0].message,
        reply.choices[0].finish_reason == "length",
    )
    text = head + (message.content or "")
    if final and text:
      # what taskbridge sends if the time runs out first
      session.final_message = text
    # Send the message back as the endpoint returned it: Gemini refuses a tool
    # call that comes back without its thought signature, which is one of the
    # endpoint's own fields.
    turn = message.model_dump(exclude_none=True)
    if wrap_up or not message.tool_calls:
      turn.pop("tool_calls", None)  # calls made at the wrap-up are not run
      if asked is not None and not wrap_up and text.strip():
        # the notes came back as a reply instead of a file
        if await read_text(session, NOTES) == notes_before:
          try:
            await session.write_file(NOTES, text)
          except taskbridge.TaskError as exc:
            await session.log(f"compact: the notes could not be written ({exc})")
        await compact(session, messages, brief, tokens)
        asked, head, rebase = None, "", True
        continue
      if message.content:
        # an audit round, or the request to go on after a cut-off reply,
        # continues from this answer
        messages.append(turn)
      if wrap_up or (message.content and not cut) or nudges == MAX_NUDGES:
        return text
      nudges, head = nudges + 1, text
      messages.append({
          "role": "user",
          "content": (
              "Your reply was cut off; continue where it stopped."
              if cut
              else "Continue the task, and finish with your summary."
          ),
      })
      continue
    nudges, head, steps = 0, "", steps + 1
    messages.append(turn)
    images = []  # view_image results; a tool message carries text only
    for call in turn["tool_calls"]:
      await session.log(
          f"{call['function']['name']} {call['function']['arguments'][:200]}"
      )
      content = await run_tool(session, call["function"], scratch_only)
      if isinstance(content, tuple):
        content, image = content
        images.append(image)
        await session.log(f"view_image: {content[:200]}")
      messages.append(
          {"role": "tool", "tool_call_id": call["id"], "content": content}
      )
    if left is not None:
      messages[-1][
          "content"
      ] += f"\n[{int(session.time_left() // 60)} minutes left]"
    if remind and max_steps is not None and max_steps - steps == remind[0]:
      messages[-1]["content"] += f"\n{remind[1]}"
      await session.log(f"reminder: {remind[1]}")
    if images:
      messages.append({
          "role": "user",
          "content": [
              {
                  "type": "text",
                  "text": "The picture from view_image:"
                  if len(images) == 1
                  else "The pictures from view_image, in the order called:",
              },
              *images,
          ],
      })
    if asked is not None:
      now = await read_text(session, NOTES)
      if now.strip() and now != notes_before:
        await compact(session, messages, brief, tokens)
        asked, rebase = None, True
      elif steps - asked >= NOTES_STEPS:
        await session.log("compact: no new notes; the conversation stays")
        asked, next_at = None, tokens + compact_at // 2
    elif (
        compact_at
        and tokens > next_at
        and (left is None or left > COMPACT_MIN_SEC)
    ):
      notes_before = await read_text(session, NOTES)
      messages.append({"role": "user", "content": NOTES_ASK.format(notes=NOTES)})
      asked = steps
      await session.log(f"compact: notes asked for at {tokens} prompt tokens")


def fields(line):
  """Splits a checklist or audit line into its `|`-separated fields.

  Args:
    line: One line of the file.

  Returns:
    The fields without the Markdown a model may wrap them in, or `None` when
    the line does not start with an item ID (a heading, a rule, a blank).
  """
  parts = [p.strip(" \t*`_") for p in line.strip().strip("|").split("|")]
  if len(parts) < 2 or not ITEM_ID.fullmatch(parts[0]):
    return None
  return parts


def hard_items(checklist):
  """Returns the IDs of the HARD items of a checklist, in order.

  The HARD or SOFT field is looked for from the right, since a requirement may
  hold a `|` of its own.

  Args:
    checklist: The checklist text, one item per line.

  Returns:
    The list of item IDs marked HARD, without repeats.
  """
  ids = []
  for line in checklist.splitlines():
    parts = fields(line)
    if not parts:
      continue
    kind = next(
        (p.upper() for p in reversed(parts[1:]) if p.upper() in ("HARD", "SOFT")),
        "",
    )
    if kind == "HARD" and parts[0] not in ids:
      ids.append(parts[0])
  return ids


def evidence_files(checklist):
  """Maps each checklist item to the files its last field names.

  The last field of a checklist line says what in the deliverables shows the
  requirement, and usually names a file.

  Args:
    checklist: The checklist text, one item per line.

  Returns:
    A dictionary from upper-case item ID to the set of lower-case file names in
    the item's last field, for the items that name any.
  """
  out = {}
  for line in checklist.splitlines():
    parts = fields(line)
    if parts and len(parts) > 2:
      names = {n.lower() for n in FILE_NAME.findall(parts[-1])}
      if names:
        out[parts[0].upper()] = names
  return out


def audit_state(audit, hard, shown):
  """Compares the worker's audit file with the checklist.

  Args:
    audit: The audit text, one `ID | verdict | delivered` line per item.
    hard: The IDs of the checklist's HARD items.
    shown: The files the checklist names per item, from `evidence_files()`.

  Returns:
    A tuple of three ID lists: the HARD items that have no audit line; the
    lines that say FAIL; and the HARD lines marked PASS whose evidence names
    none of the files the checklist names for the item, which is how a line
    looks that was filled from a register or a note instead of the design.
  """
  verdicts, evidence = {}, {}
  for line in audit.splitlines():
    parts = fields(line)
    if parts:
      verdicts[parts[0].upper()] = parts[1].upper()
      evidence[parts[0].upper()] = " ".join(parts[2:]).lower()
  missing = [i for i in hard if i.upper() not in verdicts]
  failed = [i for i, v in verdicts.items() if v.startswith("FAIL")]
  elsewhere = [
      i
      for i in hard
      if verdicts.get(i.upper(), "").startswith("PASS")
      and i.upper() in shown
      and not any(name in evidence[i.upper()] for name in shown[i.upper()])
  ]
  return missing, failed, elsewhere


def named(ids):
  """Lists IDs for a message, naming at most `IDS_SHOWN` of them.

  Args:
    ids: The item IDs.

  Returns:
    The IDs joined by commas, with a count of the ones left out.
  """
  shown = ", ".join(ids[:IDS_SHOWN])
  rest = len(ids) - IDS_SHOWN
  return f"{shown}, and {rest} more" if rest > 0 else shown


async def log_long(session, label, text, prefix="gate"):
  """Logs a long text in parts, so a run's record holds all of it.

  Args:
    session: Active `taskbridge.Session` for the task.
    label: What the text is, for the start of each log message.
    text: The text to log.
    prefix: The word each log message starts with.
  """
  parts = [text[i : i + LOG_CHARS] for i in range(0, len(text), LOG_CHARS)]
  for n, part in enumerate(parts, 1):
    await session.log(f"{prefix}: {label}, part {n} of {len(parts)}:\n{part}")


async def read_text(session, path):
  """Reads a text file in the task container.

  Args:
    session: Active `taskbridge.Session` for the task.
    path: Absolute path of the file.

  Returns:
    The file's text, or `""` if it cannot be read.
  """
  try:
    return (await session.read_file(path)).decode("utf-8", "replace")
  except taskbridge.TaskError:
    return ""


async def extract(session, task, mcp_note=""):
  """Has an extractor write the requirements checklist and returns it.

  The extractor writes one file per requirement source under `REQS`, so a
  checklist cut short by the step cap still holds every source it finished.
  The files are joined into `CHECKLIST`, which the worker's prompts name.

  Args:
    session: Active `taskbridge.Session` for the task.
    task: The task instruction.
    mcp_note: The system-prompt section on the task's own tools, or `""`.

  Returns:
    The checklist text, or `""` if none was written.
  """
  await session.log("gate: checklist starts")
  note = await agent(
      session,
      conversation(
          EXTRACTOR,
          session,
          f"## Task\n{task}",
          mcp_note + (MCP_READ_ONLY if mcp_note else ""),
          steps=EXTRACT_STEPS,
          reqs=REQS,
      ),
      WRAP_UP_SEC,
      stop=EXTRACT_OVER,
      max_steps=EXTRACT_STEPS,
      scratch_only=True,
      remind=(EXTRACT_WARN, EXTRACT_REMIND),
  )
  written = "an unknown number of"  # counted here: the note's count is a claim
  try:
    done = await session.exec(
        f"mkdir -p {REQS} && cat {REQS}/*.md > {CHECKLIST} 2>/dev/null;"
        f" ls {REQS} | grep -c '\\.md$'; true"
    )
    written = done["output"].strip() or written
  except taskbridge.TaskError as exc:
    await session.log(f"gate: the checklist files could not be joined ({exc})")
  text = await read_text(session, CHECKLIST)
  await session.log(
      f"gate: checklist has {len(text.splitlines())} lines,"
      f" {len(hard_items(text))} HARD items, {len(text)} characters, from"
      f" {written} source files; the extractor's note: {note[:2000]}"
  )
  await log_long(session, "checklist", text)
  return text


def record_lines(text):
  """Returns the records a scout listed, one string per record.

  A record line has the fields of the format, separated by `|`. Other lines of
  the reply, such as a sentence before the list, are not records.

  Args:
    text: The scout's reply.

  Returns:
    The record lines, at most `REVIEW_FILES`; empty when the scout answered
    NONE or listed nothing.
  """
  lines = []
  for line in text.splitlines():
    line = re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", line).strip().strip("`").strip("|").strip()
    if line.upper().strip(".") == "NONE":
      return []
    if "|" not in line or set(line) <= set("|-: "):
      continue
    if line.lower().startswith("path"):  # a header row
      continue
    lines.append(line)
  return lines[:REVIEW_FILES]


def verdicts(text):
  """Counts a reviewer's lines by verdict.

  Args:
    text: The reviewer's answer.

  Returns:
    The counts in the order of `VERDICTS`.
  """
  counts = dict.fromkeys(VERDICTS, 0)
  for line in text.splitlines():
    for word in VERDICTS:  # "DOES NOT COMPLY" before "COMPLIES"
      if word in line.upper():
        counts[word] += 1
        break
  return [counts[word] for word in VERDICTS]


def fitted(findings):
  """Fits the findings into the worker's task.

  Findings of up to `FINDINGS_CHARS` are returned as they are. Longer ones lose
  their COMPLIES lines first: the records follow one another, so a cut at the
  end would take the last records whole, their DOES NOT COMPLY lines included.
  What is still too long after that is cut at the end. The file keeps it all.

  Args:
    findings: The reviewers' answers, one record after the other.

  Returns:
    The findings to put into the worker's task.
  """
  if len(findings) <= FINDINGS_CHARS:
    return findings
  kept = []
  for line in findings.splitlines():
    upper = line.upper()
    verdict = next((w for w in VERDICTS if w in upper), "")
    if verdict != "COMPLIES" or line.startswith("### Record "):  # a heading
      kept.append(line)
  short = "\n".join(kept)
  if len(short) > FINDINGS_CHARS:
    short = f"{short[:FINDINGS_CHARS]}\n[... cut here]"
  return (
      f"{short}\n[The lines that say COMPLIES are left out here to keep this"
      f" short; all of it is in {FINDINGS}]"
  )


async def review(session, task, mcp_note=""):
  """Has the records under review checked one at a time and returns the findings.

  A scout reads the task and lists the records of work done by others that the
  task has the worker review or answer for; a task that asks for new work only
  gets NONE and nothing more happens. Each record then goes to a reviewer in a
  conversation that holds the task and that record alone. The list and every
  reviewer's answer are logged whole, so a run's record shows what was looked
  at and what was found.

  Args:
    session: Active `taskbridge.Session` for the task.
    task: The task instruction.
    mcp_note: The system-prompt section on the task's own tools, or `""`.

  Returns:
    The findings for the worker, or `""` if no record was checked.
  """
  await session.log("review: scout starts")
  extra = mcp_note + (MCP_LOOK_ONLY if mcp_note else "")
  note = await agent(
      session,
      conversation(
          SCOUT,
          session,
          f"## Task\n{task}",
          extra,
          steps=SCOUT_STEPS,
          files=REVIEW_FILES,
      ),
      WRAP_UP_SEC,
      stop=SCOUT_OVER,
      max_steps=SCOUT_STEPS,
      scratch_only=True,
      remind=(SCOUT_WARN, SCOUT_REMIND),
  )
  records = record_lines(note)
  await session.log(f"review: the scout listed {len(records)} record(s)")
  await log_long(session, "records", note or "(no answer)", prefix="review")
  parts, totals = [], [0, 0, 0]
  for n, record in enumerate(records, 1):
    left = session.time_left()
    if left is not None and left < GATE_MIN_SEC:
      await session.log(f"review: record {n} not checked, {left:.0f} s left")
      break
    if 0 < TOKEN_BUDGET <= TOKENS_USED:
      await session.log(f"review: record {n} not checked, token budget used")
      break
    await session.log(f"review: record {n} of {len(records)} starts: {record[:300]}")
    found = await agent(
        session,
        conversation(
            REVIEWER,
            session,
            f"## Task\n{task}\n\n## Record to check\n{record}",
            extra,
            steps=REVIEW_STEPS,
        ),
        WRAP_UP_SEC,
        stop=REVIEW_OVER,
        max_steps=REVIEW_STEPS,
        scratch_only=True,
        remind=(REVIEW_WARN, REVIEW_REMIND),
    )
    counts = verdicts(found)
    totals = [a + b for a, b in zip(totals, counts)]
    await session.log(
        f"review: record {n} done: "
        + ", ".join(f"{c} {word}" for c, word in zip(counts, VERDICTS))
        + f", {len(found)} characters"
    )
    await log_long(session, f"record {n} findings", found or "(no answer)", prefix="review")
    if found.strip():
      parts.append(f"### Record {n}: {record}\n\n{found.strip()}")
  findings = "\n\n".join(parts)
  if findings:
    try:
      await session.write_file(FINDINGS, findings)
    except taskbridge.TaskError as exc:
      await session.log(f"review: the findings could not be written ({exc})")
  await session.log(
      f"review: ends: {len(parts)} of {len(records)} record(s) checked, "
      + ", ".join(f"{c} {word}" for c, word in zip(totals, VERDICTS))
  )
  return findings


async def audit(session, work, hard, shown):
  """Sends the worker back to audit its deliverables, for up to `GATE_ROUNDS`.

  The first round asks for the audit file. After each round the harness reads
  the file itself: the worker saying it is done is not taken for the count.
  With a checklist, a later round names the HARD items that still have no line,
  the lines that still say FAIL, and the lines whose evidence comes from
  another file than the checklist names. Without a checklist there is nothing
  to compare the file with, so there is one round.

  Args:
    session: Active `taskbridge.Session` for the task.
    work: The worker's conversation, continued in place.
    hard: The IDs of the checklist's HARD items; empty without a checklist.
    shown: The files the checklist names per item, from `evidence_files()`.

  Returns:
    The worker's latest summary, or `""` if no round produced one.
  """
  summary = ""
  ask = (
      AUDIT.format(checklist=CHECKLIST, audit=AUDIT_FILE)
      if hard
      else AUDIT_FREE.format(audit=AUDIT_FILE)
  )
  for n in range(1, GATE_ROUNDS + 1):
    left = session.time_left()
    if left is not None and left < GATE_MIN_SEC:
      await session.log(f"gate: no audit round {n}, {left:.0f} s left")
      break
    await session.log(f"gate: audit {n} starts")
    work.append({"role": "user", "content": ask})
    summary = (
        await agent(
            session,
            work,
            WRAP_UP_SEC,
            stop=STEP_OVER,
            final=True,
            max_steps=AUDIT_STEPS,
        )
        or summary
    )
    text = await read_text(session, AUDIT_FILE)
    missing, failed, elsewhere = audit_state(text, hard, shown)
    await session.log(
        f"gate: audit {n} done: {len(text.splitlines())} lines,"
        f" {len(hard) - len(missing)} of {len(hard)} HARD items have a line,"
        f" {len(failed)} FAIL, {len(elsewhere)} with evidence from another file"
        " than the checklist names"
    )
    await log_long(session, f"audit {n}", text)
    if not hard or not (missing or failed or elsewhere):
      break
    findings = []
    if missing:
      findings.append(
          f"{len(missing)} HARD items of the checklist have no line:"
          f" {named(missing)}."
      )
    if failed:
      findings.append(f"{len(failed)} lines still say FAIL: {named(failed)}.")
    if elsewhere:
      findings.append(
          f"{len(elsewhere)} lines say PASS on evidence from another file than"
          " the one the checklist names for the item. A register row or a note"
          " shows that a rule is listed, not that the design meets it. For"
          " each, read the value from the file the checklist names, judge the"
          f" design itself, and rewrite the line: {named(elsewhere)}."
      )
    ask = AUDIT_MORE.format(audit=AUDIT_FILE, findings="\n".join(findings))
  return summary


async def solve(session):
  """Runs the checklist, the review of records, the worker and the audit.

  Args:
    session: Active `taskbridge.Session` for the task.

  Returns:
    The worker's latest summary.
  """
  task = session.instruction
  try:  # compact() lists the files changed after this mark
    await session.exec(f"mkdir -p {os.path.dirname(NOTES)} && touch {START_MARK}")
  except taskbridge.TaskError as exc:
    await session.log(f"compact: no start mark ({exc})")
  mcp_note = await connect_mcp(session)
  left = session.time_left()
  roomy = left is None or left >= GATE_MIN_SEC  # a short task gets neither
  checklist = await extract(session, task, mcp_note) if LEDGER and roomy else ""
  hard = hard_items(checklist)
  brief = task
  if checklist.strip():
    if len(checklist) > CHECKLIST_CHARS:
      checklist = (
          f"{checklist[:CHECKLIST_CHARS]}\n[... cut here; the whole list is in"
          f" {CHECKLIST}]"
      )
    brief += LEDGER_NOTE.format(path=CHECKLIST, checklist=checklist)
  left = session.time_left()
  findings = (
      await review(session, task, mcp_note)
      if REVIEW and (left is None or left >= GATE_MIN_SEC)
      else ""
  )
  if findings:
    brief += REVIEW_NOTE.format(path=FINDINGS, findings=fitted(findings))
  work = conversation(SYSTEM, session, brief, mcp_note)
  summary = await agent(
      session, work, WRAP_UP_SEC, final=True, compact_at=COMPACT_AT
  )
  if GATE_ROUNDS > 0 and roomy:
    summary = (
        await audit(session, work, hard, evidence_files(checklist)) or summary
    )
  return summary or session.final_message


if __name__ == "__main__":
  taskbridge.run(solve)
