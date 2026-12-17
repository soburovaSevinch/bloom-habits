from datetime import date

import pytest

from bloom_habits.cli import main
from bloom_habits.garden import render_row
from bloom_habits.models import Habit


@pytest.fixture
def bloom(tmp_path, capsys):
    """Run a command against a temporary file and return (exit code, output)."""

    def run_command(*args: str) -> tuple[int, str]:
        exit_code = main(["--file", str(tmp_path / "habits.json"), *args])
        captured = capsys.readouterr()
        return exit_code, captured.out + captured.err

    return run_command


def test_row_puts_today_last():
    habit = Habit("read", {date(2026, 3, 10)})

    assert render_row(habit, today=date(2026, 3, 10), days=3) == "· · ✿"


def test_add_complete_and_show(bloom):
    bloom("add", "read")
    bloom("done", "read")

    exit_code, output = bloom("show", "--days", "3")

    assert exit_code == 0
    assert "streak 1, best 1" in output


def test_empty_garden_explains_what_to_do(bloom):
    assert "bloom add" in bloom("show")[1]


def test_removed_habit_is_gone(bloom):
    bloom("add", "read")
    bloom("remove", "read")

    assert "empty" in bloom("show")[1]


def test_unknown_habit_is_a_friendly_error(bloom):
    exit_code, output = bloom("done", "fly")

    assert exit_code == 1
    assert "No habit called 'fly'" in output


def test_duplicate_habit_is_rejected(bloom):
    bloom("add", "read")

    assert bloom("add", "read")[0] == 1
