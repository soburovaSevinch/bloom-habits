"""The command line interface."""

import argparse
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from bloom_habits.garden import render_garden
from bloom_habits.models import Habit
from bloom_habits.storage import HabitStore

DEFAULT_PATH = Path.home() / ".bloom-habits.json"


class HabitError(Exception):
    """A problem the user can fix, shown without a traceback."""


def add_habit(habits: dict[str, Habit], name: str) -> str:
    if name in habits:
        raise HabitError(f"'{name}' is already in your garden.")
    habits[name] = Habit(name)
    return f"Planted '{name}'."


def complete_habit(habits: dict[str, Habit], name: str, today: date) -> str:
    if name not in habits:
        raise HabitError(f"No habit called '{name}'. Add it with: bloom add \"{name}\"")
    habit = habits[name]
    if not habit.complete(today):
        return f"'{name}' is already done for today."
    return f"'{name}' bloomed! Current streak: {habit.current_streak(today)}."


def remove_habit(habits: dict[str, Habit], name: str) -> str:
    if name not in habits:
        raise HabitError(f"No habit called '{name}'.")
    del habits[name]
    return f"Removed '{name}'."


def positive_int(text: str) -> int:
    number = int(text)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bloom", description="Grow good habits, one day at a time."
    )
    parser.add_argument(
        "--file", type=Path, default=DEFAULT_PATH, help="where habits are saved"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    for command, description in (
        ("add", "plant a new habit"),
        ("done", "mark a habit as done today"),
        ("remove", "remove a habit and its history"),
    ):
        subparser = commands.add_parser(command, help=description)
        subparser.add_argument("name")

    show = commands.add_parser("show", help="show your garden")
    show.add_argument("--days", type=positive_int, default=14)
    return parser


def run(args: argparse.Namespace, today: date) -> str:
    """Carry out one command and return the message to print."""
    store = HabitStore(args.file)
    habits = store.load()

    match args.command:
        case "add":
            message = add_habit(habits, args.name)
        case "done":
            message = complete_habit(habits, args.name, today)
        case "remove":
            message = remove_habit(habits, args.name)
        case _:
            return render_garden(habits.values(), today, args.days)

    store.save(habits)
    return message


def main(argv: Sequence[str] | None = None) -> int:
    # Windows may use a legacy encoding that cannot print the flowers.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    args = build_parser().parse_args(argv)
    try:
        print(run(args, date.today()))
    except HabitError as error:
        print(error, file=sys.stderr)
        return 1
    return 0
