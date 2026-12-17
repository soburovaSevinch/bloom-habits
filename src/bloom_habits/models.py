"""The habit itself: what was done, when, and for how many days in a row."""

from dataclasses import dataclass, field
from datetime import date, timedelta

ONE_DAY = timedelta(days=1)


@dataclass
class Habit:
    """Something you want to do every day."""

    name: str
    completed_on: set[date] = field(default_factory=set)

    def complete(self, day: date) -> bool:
        """Mark the day as done. Return False if it already was."""
        if day in self.completed_on:
            return False
        self.completed_on.add(day)
        return True

    def current_streak(self, today: date) -> int:
        """Count the consecutive days done up to today.

        An unfinished today does not break the streak: there is still time.
        """
        day = today if today in self.completed_on else today - ONE_DAY
        streak = 0
        while day in self.completed_on:
            streak += 1
            day -= ONE_DAY
        return streak

    def longest_streak(self) -> int:
        """Return the length of the best run of consecutive days."""
        longest = current = 0
        previous = None
        for day in sorted(self.completed_on):
            follows_previous = previous is not None and day - previous == ONE_DAY
            current = current + 1 if follows_previous else 1
            longest = max(longest, current)
            previous = day
        return longest
