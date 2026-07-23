import json
from pathlib import Path

from src.taskmanager.storage import load_tasks, save_tasks


def test_save_and_load_tasks():
    tasks = [
        {"title": "Learn Python", "completed": False},
        {"title": "Write Tests", "completed": True}
    ]

    save_tasks(tasks)

    loaded = load_tasks()

    assert loaded == tasks


def test_load_returns_list():
    tasks = load_tasks()

    assert isinstance(tasks, list)