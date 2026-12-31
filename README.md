# python-learning

My journey learning Python, from zero to automation.

## Why

I'm learning Python for:

- Infrastructure as Code (IaC)
- Automation and scripting
- DevOps, platform and cloud engineering
- AI engineering: building with existing AI models, not training them
- Working with databases

## How this repo works

- One folder per topic: `01-basics/`, `02-collections-and-loops/`, and so on. The numbers are the learning order, not a schedule.
- Each exercise is its own `.py` file, named after what it does (e.g. `disk_usage_report.py`).
- Bigger multi-file builds go in `projects/`.
- Commit after every exercise, with a message that says what I learned.

## Progress

| Topic | Covers | Done |
|-------|--------|------|
| `01-basics` | Setup, variables, strings, input/output | ☐ |
| `02-collections-and-loops` | Lists, dicts, loops | ☐ |
| `03-functions-and-modules` | Functions and modules | ☐ |
| `04-files-and-paths` | Files and the `os` / `pathlib` modules | ☐ |
| `05-errors-and-logging` | Errors, exceptions, logging | ☐ |
| `06-shell-commands` | Running shell commands with `subprocess` | ☐ |
| `07-json-yaml-apis` | JSON, YAML and APIs with `requests` | ☐ |
| `projects` | First automation project | ☐ |
| `08-ai-engineering` | Calling AI models from Python, prompts, structured output, tools and agents, keeping API keys safe | ☐ |

## Project roadmap

Each project builds on the one before. They go in `projects/`.

| # | Project | What it does | Needs topics | Done |
|---|---------|--------------|--------------|------|
| 1 | Homelab health check | Checks disk, services and logs across Linux servers | 01 to 06 | ☐ |
| 2 | Terraform plan checker | Fails a GitLab CI job if a plan would delete something important | 01 to 07 | ☐ |
| 3 | Azure tidy-up report | Lists untagged or unused resources, with read-only access | 01 to 07 | ☐ |
| 4 | Log explainer | Sends errors to a local AI model for a plain-English summary | 01 to 08 | ☐ |
| 5 | Ops agent | Investigates problems with read-only tools (LangGraph), and asks before changing anything | 01 to 08 | ☐ |

## Languages roadmap

Python is the main language. The others are learned alongside it, in this order.

| Language | Used for | When | Goal |
|----------|----------|------|------|
| JSON | Data from APIs and tools | With topics 02 and 07 | Know the rules |
| YAML | Ansible, GitLab CI, Kubernetes | With topics 02 and 07 | Write without help |
| Bash | Short Linux scripts, CI jobs | Now, in small amounts | Write without help |
| HCL | Terraform | Ongoing, in the homelab | Write without help |
| PowerShell | Azure and Microsoft admin | After topic 03 | Read well, write with the docs |
| Bicep | Azure IaC | Last | Read well, write with the docs |

JSON and YAML are practised in this repo. The others are practised elsewhere.

## Notes to self

<!-- Things I got stuck on, and how I got unstuck. -->
- 2026-12-20: Set up Python 3.14 on Ubuntu.
