# LDG: a Git-backed personal ledger
**LDG is an ultra-lightweight notion alternative**

LDG is a local-first CLI tool for managing projects, notes, tasks, and time tracking. It stores everything in plain text (Markdown & CSV) and automatically versions your data using Git.

## Core ideas
- Two repositories
  - one for the ldg tool (code)
  - one for your personal ledger (data)
- Git is the storage backend
- CLI-based
- Hooks integrate Git commits automatically

## Repository layout (ledger repo)
Your personal ledger repository looks like this:
```
personal-ledger/
├── projects/
│   └── <project-name>/
│       ├── events.csv
│       └── notes/
│           └── YYYY-MM-DD-title.md
├── sessions/
│   └── sessions.csv
├── todos.csv
└── README.md
```
This repository is your data.

## Installation
1. Clone the ldg tool repository

`git clone https://github.com/porhJ/personal_ledger.git`

Make the script executable:

`chmod +x ~/ldg/ldg`

2. Put `ldg` on your PATH

```
mkdir -p ~/.local/bin
ln -s ~/ldg/ldg ~/.local/bin/ldg
```

## Set up your ledger repository
Create a separate repository for your data:
```
mkdir ~/personal_ledger
cd ~/personal_ledger
git init
```
Tell ldg where the ledger lives:
```
export LDG_HOME="$HOME/personal_ledger"
```
Make it permanent by adding to ~/.bashrc or ~/.zshrc:
```
export LDG_HOME="$HOME/personal-ledger"
```

## Basic usage (step by step)
Basic usage (step by step)
1. Create a project

ldg create calc2

Creates:
```
projects/calc2/
├── events.csv
└── notes/
```
2. Write a manual note
```
ldg note calc2 "EKF linearization issue"
```
- creates a Markdown note
- indexes it in events.csv
- opens it in your editor

3. Start and end a work session
```
ldg start calc2
```
Later:
```
ldg end
```

This appends one row to sessions/sessions.csv and commits it.

4. Check session status
```
ldg status
```

Shows:
- active project
- start time
- elapsed minutes

5. To-do list

Add a to-do:
```
ldg todo --add calc2 "do practice test" -d 2026-01-20
```

List all open to-dos:
```
ldg todo -ls
```

Project-specific to-dos:
```
ldg todo --ls -p calc2
```
Show all items (including close ones)
```
ldg todo --ls -a
```
Mark done
```
ldg todo --done
```

## Git hook integration (automatic logging)

You can automatically log Git commits from any project.

Install hook for a project
```
ldg hook /path/to/project /path/to/personal-ledger
```

After this, every git commit in that project will automatically record an event in the ledger. And also it will autometically create a project inside the projects folder.
