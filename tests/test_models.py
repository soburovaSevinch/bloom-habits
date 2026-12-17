from datetime import date, timedelta

from bloom_habits.models import Habit

TODAY = date(2026, 3, 10)


def habit_done(*days_ago: int) -> Habit:
    return Habit("read", {TODAY - timedelta(days=days) for days in days_ago})


def test_new_habit_has_no_streak():
    habit = habit_done()

    assert habit.current_streak(TODAY) == 0
    assert habit.longest_streak() == 0


def test_current_streak_counts_consecutive_days():
    assert habit_done(0, 1, 2, 5).current_streak(TODAY) == 3


def test_unfinished_today_keeps_the_streak():
    assert habit_done(1, 2).current_streak(TODAY) == 2


def test_missed_yesterday_resets_the_streak():
    assert habit_done(2, 3).current_streak(TODAY) == 0


def test_longest_streak_can_be_in_the_past():
    assert habit_done(0, 4, 5, 6, 7).longest_streak() == 4


def test_completing_twice_counts_once():
    habit = habit_done()

    assert habit.complete(TODAY) is True
    assert habit.complete(TODAY) is False
    assert habit.completed_on == {TODAY}
