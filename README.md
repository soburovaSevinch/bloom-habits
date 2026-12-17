# 🌸 bloom-habits

A habit tracker for the terminal. Every day you keep a habit, a flower grows.

```text
read          · · ✿ · ✿ ✿ ✿ · · ✿ ✿ ✿ ✿ ✿  streak 5, best 5
drink water   · ✿ ✿ ✿ · ✿ ✿ ✿ ✿ ✿ ✿ ✿ ✿ ✿  streak 9, best 9
write python  ✿ · · · ✿ · ✿ ✿ · · ✿ ✿ ✿ ·  streak 3, best 3
```

Today is on the right. A day you haven't finished yet doesn't break your streak.

## Install

Needs Python 3.11 or newer, and nothing else.

```bash
git clone https://github.com/soburovaSevinch/bloom-habits.git
cd bloom-habits
pip install .
```

## Use

```bash
bloom add "read"         # plant a habit
bloom done "read"        # mark it as done today
bloom show --days 30     # look at your garden
bloom remove "read"      # remove a habit and its history
```

Habits are saved in `~/.bloom-habits.json`. Use `bloom --file <path> ...` to keep them elsewhere.

## How the code is organised

| File | Job |
| --- | --- |
| [`models.py`](src/bloom_habits/models.py) | What a habit is and how streaks are counted |
| [`storage.py`](src/bloom_habits/storage.py) | Saving and loading JSON |
| [`garden.py`](src/bloom_habits/garden.py) | Drawing the garden |
| [`cli.py`](src/bloom_habits/cli.py) | Commands and messages |

The streak logic takes today's date as an argument, so its tests never depend on the clock.

## Develop

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
