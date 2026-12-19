
import pytest
import task_summary_analyzer as sa


# SA-01: Collect valid tasks
def test_collect_valid_tasks(monkeypatch):
    inputs = iter(["Study Python", "1", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasks = sa.collect_tasks(1)

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Study Python"
    assert tasks[0]["category"] == "Study"
    assert tasks[0]["status"] == "Completed"


# SA-02: Zero tasks
def test_zero_tasks_report(capsys):
    sa.generate_report([])

    output = capsys.readouterr().out
    assert "Total number of tasks:       0" in output
    assert "Completed tasks:             0" in output
    assert "Pending tasks:               0" in output
    assert "0.0%" in output


# SA-03: Invalid category
def test_invalid_category(monkeypatch, capsys):
    inputs = iter(["Task", "9", "1", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasks = sa.collect_tasks(1)

    assert tasks[0]["category"] == "Study"
    assert "Invalid selection" in capsys.readouterr().out


# SA-04: Invalid status
def test_invalid_status(monkeypatch, capsys):
    inputs = iter(["Task", "1", "9", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasks = sa.collect_tasks(1)

    assert tasks[0]["status"] == "Completed"
    assert "Invalid selection" in capsys.readouterr().out


# SA-05: All tasks completed
def test_all_tasks_completed(capsys):
    tasks = [
        {"title": "Task 1", "category": "Study", "status": "Completed"},
        {"title": "Task 2", "category": "Work", "status": "Completed"}
    ]

    sa.generate_report(tasks)

    output = capsys.readouterr().out
    assert "Completed tasks:             2" in output
    assert "Pending tasks:               0" in output
    assert "100.0%" in output


# SA-06: All tasks pending
def test_all_tasks_pending(capsys):
    tasks = [
        {"title": "Task 1", "category": "Study", "status": "Pending"},
        {"title": "Task 2", "category": "Work", "status": "Pending"}
    ]

    sa.generate_report(tasks)

    output = capsys.readouterr().out
    assert "Completed tasks:             0" in output
    assert "Pending tasks:               2" in output
    assert "0.0%" in output


# SA-07: Mixed completed and pending tasks
def test_mixed_task_statuses(capsys):
    tasks = [
        {"title": "Task 1", "category": "Study", "status": "Completed"},
        {"title": "Task 2", "category": "Work", "status": "Pending"},
        {"title": "Task 3", "category": "Health", "status": "Completed"},
        {"title": "Task 4", "category": "Personal", "status": "Pending"}
    ]

    sa.generate_report(tasks)

    output = capsys.readouterr().out
    assert "Total number of tasks:       4" in output
    assert "Completed tasks:             2" in output
    assert "Pending tasks:               2" in output
    assert "50.0%" in output


# SA-08: Invalid task count
def test_invalid_task_count(monkeypatch, capsys):
    inputs = iter(["abc", "-2", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    count = sa.read_task_count()

    assert count == 3
    output = capsys.readouterr().out
    assert "Invalid number" in output
    assert "positive whole number" in output


# SA-09: Category-wise summary
def test_category_wise_summary(capsys):
    tasks = [
        {"title": "Task 1", "category": "Study", "status": "Pending"},
        {"title": "Task 2", "category": "Study", "status": "Completed"},
        {"title": "Task 3", "category": "Work", "status": "Pending"},
        {"title": "Task 4", "category": "Health", "status": "Completed"}
    ]

    sa.generate_report(tasks)

    output = capsys.readouterr().out
    assert "Study      2" in output
    assert "Work       1" in output
    assert "Health     1" in output
    assert "Personal   0" in output


# SA-10: Total task count
def test_total_task_count(capsys):
    tasks = [
        {"title": "Task 1", "category": "Study", "status": "Pending"},
        {"title": "Task 2", "category": "Work", "status": "Completed"},
        {"title": "Task 3", "category": "Health", "status": "Pending"}
    ]

    sa.generate_report(tasks)

    output = capsys.readouterr().out
    assert "Total number of tasks:       3" in output
