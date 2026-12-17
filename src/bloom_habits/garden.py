"""Drawing habits as a little garden."""

from collections.abc import Iterable
from datetime import date, timedelta

from bloom_habits.models import Habit

FLOWER = "✿"
SOIL = "·"


def render_row(habit: Habit, today: date, days: int) -> str:
    """Draw one symbol per day, oldest first and today last."""
    first_day = today - timedelta(days=days - 1)
    return " ".join(
        FLOWER if first_day + timedelta(days=offset) in habit.completed_on else SOIL
        for offset in range(days)
    )


def render_garden(habits: Iterable[Habit], today: date, days: int = 14) -> str:
    """Draw every habit with its recent days and streaks."""
    habits = list(habits)
    if not habits:
        return "Your garden is empty. Plant a habit with: bloom add <name>"

    name_width = max(len(habit.name) for habit in habits)
    return "\n".join(
        f"{habit.name:<{name_width}}  {render_row(habit, today, days)}"
        f"  streak {habit.current_streak(today)}, best {habit.longest_streak()}"
        for habit in habits
    )
