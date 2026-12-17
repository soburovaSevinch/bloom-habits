from datetime import date

from bloom_habits.models import Habit
from bloom_habits.storage import HabitStore


def test_missing_file_means_no_habits(tmp_path):
    assert HabitStore(tmp_path / "habits.json").load() == {}


def test_saved_habits_can_be_loaded_back(tmp_path):
    store = HabitStore(tmp_path / "nested" / "habits.json")
    habits = {"kitob o‘qish": Habit("kitob o‘qish", {date(2026, 3, 8)})}

    store.save(habits)

    assert store.load() == habits
