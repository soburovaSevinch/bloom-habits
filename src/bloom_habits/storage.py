"""Saving habits to a JSON file and loading them back."""

import json
from datetime import date
from pathlib import Path

from bloom_habits.models import Habit


class HabitStore:
    """Keeps habits in a single, human-readable JSON file."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> dict[str, Habit]:
        """Return the saved habits by name, or an empty dict on first use."""
        if not self._path.exists():
            return {}
        saved = json.loads(self._path.read_text(encoding="utf-8"))
        return {
            name: Habit(name, {date.fromisoformat(day) for day in days})
            for name, days in saved.items()
        }

    def save(self, habits: dict[str, Habit]) -> None:
        """Write every habit, replacing the file only once the data is complete."""
        data = {
            name: [day.isoformat() for day in sorted(habit.completed_on)]
            for name, habit in habits.items()
        }
        self._path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self._path.with_suffix(".tmp")
        temporary.write_text(
            json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        temporary.replace(self._path)
