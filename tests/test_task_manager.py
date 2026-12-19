
import pytest
import task_manager as tm


@pytest.fixture(autouse=True)
def reset_tasks():
    """Reset task data before every test."""
    tm.tasks.clear()
    tm.next_task_id = 1


# TM-01: Add valid task
def test_add_valid_task(monkeypatch, capsys):
    inputs = iter(["Study Python", "Complete pytest practice", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tm.add_task()

    assert len(tm.tasks) == 1
    assert tm.tasks[0]["title"] == "Study Python"
    assert tm.tasks[0]["category"] == "Study"
    assert tm.tasks[0]["status"] == "Pending"
    assert tm.tasks[0]["id"] == 1
    assert "Task added successfully" in capsys.readouterr().out


# TM-02: Empty title
def test_empty_title(monkeypatch, capsys):
    inputs = iter(["", "Study Python", "Description", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tm.add_task()

    assert tm.tasks[0]["title"] == "Study Python"
    assert "Input cannot be empty" in capsys.readouterr().out


# TM-03: Empty description
def test_empty_description(monkeypatch, capsys):
    inputs = iter(["Task title", "", "Valid description", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tm.add_task()

    assert tm.tasks[0]["description"] == "Valid description"
    assert "Input cannot be empty" in capsys.readouterr().out


# TM-04: Invalid category
def test_invalid_category(monkeypatch, capsys):
    inputs = iter(["Task", "Description", "9", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tm.add_task()

    assert tm.tasks[0]["category"] == "Study"
    assert "Invalid selection" in capsys.readouterr().out


# TM-05: Display empty list
def test_display_empty_list(capsys):
    tm.display_all_tasks()

    assert "No tasks available." in capsys.readouterr().out


# TM-06: Search valid ID
def test_search_valid_id(monkeypatch, capsys):
    tm.tasks.append({
        "id": 1,
        "title": "Study Python",
        "description": "Practice coding",
        "category": "Study",
        "status": "Pending"
    })

    monkeypatch.setattr("builtins.input", lambda _: "1")
    tm.search_task()

    output = capsys.readouterr().out
    assert "Study Python" in output
    assert "Task ID:     1" in output


# TM-07: Search invalid ID
def test_search_invalid_id(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "99")

    tm.search_task()

    assert "Task not found." in capsys.readouterr().out


# TM-08: Update task status
def test_update_task_status(monkeypatch, capsys):
    tm.tasks.append({
        "id": 1,
        "title": "Study Python",
        "description": "Practice coding",
        "category": "Study",
        "status": "Pending"
    })

    inputs = iter(["1", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tm.update_task_status()

    assert tm.tasks[0]["status"] == "Completed"
    assert "status updated to Completed" in capsys.readouterr().out


# TM-09: Delete existing task
def test_delete_task(monkeypatch, capsys):
    tm.tasks.append({
        "id": 1,
        "title": "Study Python",
        "description": "Practice coding",
        "category": "Study",
        "status": "Pending"
    })

    monkeypatch.setattr("builtins.input", lambda _: "1")
    tm.delete_task()

    assert len(tm.tasks) == 0
    assert "deleted successfully" in capsys.readouterr().out


# TM-10: Invalid menu choice
def test_invalid_menu_choice(monkeypatch, capsys):
    inputs = iter(["9", "8"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tm.main()

    output = capsys.readouterr().out
    assert "Invalid menu choice" in output
    assert "Goodbye!" in output
