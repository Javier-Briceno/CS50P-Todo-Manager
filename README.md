# CS50P Todo Manager

Command-line to-do manager that stores tasks in Markdown. Final project for Harvard's CS50P.

## Example

Starting in a directory without a task file:

```console
$ python project.py add Buy milk
Task added:  - [ ] Buy milk
$ python project.py list
0: - [ ] Buy milk
$ python project.py done 0
Marked as done: - [x] Buy milk
```

[Video demo](https://youtu.be/ElDv_rf2Aog)

## Limit

This is a completed course project. It uses a single local file, `todo.md`,
in the current directory. Use a separate file for other Markdown notes.

## How it works

Each task occupies one line. The parser reads the checkbox, title and
optional context, tags and due date. Use the index from `list` with
`done` to rewrite the file with that task checked.

## Setup

Run the commands above from the project directory with Python 3.11 or
later. The application uses only the standard library. To add a deadline
and check the agenda for that date:

```sh
python project.py add Submit report "@work" "#writing" "!2027-01-15"
python project.py agenda 2027-01-15
```

## Tests

With uv installed, run the following from the project directory.

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked pytest
```
