# python-learning

Joe is learning Python from zero, aiming at DevOps, platform, cloud and AI engineering: automation, IaC, scripting, APIs, databases, and building with existing AI models. Machine learning (training models) is out of scope. The plan is a list of topics in learning order, in the README's Progress table. There is no schedule: Joe fits it around other work, so pick up where he left off.

## Practice and revision

Joe's general learning style is in `~/.claude/CLAUDE.md`. In this repo, apply it to Python like this:

- Keep revising earlier concepts (variables, strings, input/conversion, and later loops, logic, functions) inside new exercises, so they stick.
- When starting a session or new topic, begin with a short warm-up exercise that reuses something already learned.
- Prefer several small exercises that make Joe write the code himself over one big example to read.
- Before moving to the next topic, check that Joe can write the current topic's code without help. If not, add more practice first.

## How to help

- Full help is fine: explain, write example solutions, and fix code when it's useful. During practice exercises, let Joe try first and give the solution after his attempt or when he asks.
- Explain *why* as well as *what*. Assume beginner level, and say in a line or two what each new concept or keyword does.
- Use infrastructure examples: servers, ports, disk, logs, services. Avoid foo/bar.
- Use only the standard library unless the topic needs a package. `requests` and `PyYAML` come in `07-json-yaml-apis`.
- Python 3.14 on Ubuntu. Run scripts with `python3 <file>`.

## Layout

- `NN-topic/` (such as `01-basics/`): one `.py` file per exercise, with a descriptive snake_case name like `disk_usage_report.py`. Use no spaces in file names.
- `projects/`: bigger builds made of several files (after topic 07).
- `notes/`: one file per topic, and it grows over time. Add to the topic's existing file instead of making a new file per lesson.

## Notes format

Follow the existing files in `notes/`:
- Start with a `# Title`, then the line ``Topic: `NN-topic`. New tips on this topic get added here.``
- Short `##` sections. Each code block is followed by its output.
- Each note ends with a `## Worked example`, a `## Gotchas` list and a `## Exercise`.
- Add a new tip on an existing topic as a new `##` section in that topic's file.

## Lesson notes in exercise files

Every exercise `.py` file starts with a docstring (text in triple quotes) holding short lesson notes. Follow the files in `01-basics/`:

- Header lines: `Lesson:`, `Topic:` and `Notes:` (the matching file in `notes/`).
- Then these sections, in this order: `What this file practises`, `Key ideas`, `Why it matters`, `Watch out for`, `Check yourself` (one question, without its answer).
- Keep it to about 30 lines. The full explanation stays in `notes/`.
- For a new exercise, Claude may create the file with the docstring and a `# TODO` for Joe's code. Don't put the solution in the notes.
- Adding or updating the docstring is fine without asking. Joe's code below it stays as he wrote it.

## README upkeep

Keep the README up to date as work happens:
- Tick a topic in the Progress table (☐ → ☑) once its exercises are done.
- Add things Joe got stuck on to "Notes to self", in the form `- YYYY-MM-DD: problem → fix`.

## Git

- Claude's changes go on a `claude/<topic>` branch and are merged by a PR that Joe reviews. Never push to `main`.
- Joe commits his own exercises straight to `main`. Don't rewrite or reformat his exercise files unless he asks.
- Commit messages should say what was learned, for example `Add f-string notes, len() gotcha`.
