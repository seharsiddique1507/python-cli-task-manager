<div align="center">
  <img src="assets/cli-task-manager-banner.gif" alt="Animated CLI Task Manager banner" width="100%">

  # Python CLI Task Manager
  **A two-program Python project for organizing tasks and analyzing progress.**

  [Features](#project-overview) · [Programs](#description-of-both-programs) · [Installation](#how-to-run-both-programs) · [Screenshots](#program-screenshots) · [Tests](#unit-cases--test-cases-with-test-results)

  ![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
  ![CLI](https://img.shields.io/badge/Interface-Command%20Line-142D4E)
  ![Status](https://img.shields.io/badge/Project-Completed-2E8B57)
</div>


<div align="center">

### 🚀 Explore Project

[![Features](https://img.shields.io/badge/✨_Features-Explore-142D4E?style=for-the-badge)](#project-overview)
[![Programs](https://img.shields.io/badge/🐍_Programs-View-3776AB?style=for-the-badge)](#description-of-both-programs)
[![Installation](https://img.shields.io/badge/⚡_Installation-Run-2E8B57?style=for-the-badge)](#how-to-run-both-programs)
[![Screenshots](https://img.shields.io/badge/🖥️_Screenshots-Preview-6C5CE7?style=for-the-badge)](#program-screenshots)
[![Tests](https://img.shields.io/badge/🧪_Tests-Results-E67E22?style=for-the-badge)](#unit-cases--test-cases-with-test-results)

</div>


## Project Overview

**Project Name:** Project Studio: CLI Task Manager  
**Repository Name:** `python-cli-task-manager`

The CLI Task Manager is a command-line application that helps users organize and manage daily tasks. It supports adding tasks, viewing all tasks, searching by task ID or title, updating task status, deleting tasks, filtering tasks by category, counting tasks, and generating task progress summaries.

This repository contains **two separate and independently executable Python programs**. Program 1 manages tasks interactively in its own running session. Program 2 independently collects task information and analyzes it; it does not depend on Program 1 or its data.

### Main Features

- Create tasks with a unique ID, title, description, category, and initial `Pending` status.
- View, search, update, and delete tasks.
- Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
- Count total, pending, and completed tasks.
- Collect a separate set of tasks and produce a progress report.
- Validate empty text, menu choices, categories, statuses, task IDs, and task counts.

## Description of Both Programs

### 1. `task_manager.py` — CLI Task Manager

This is an interactive, menu-based application. The menu remains available until the user selects Exit.

| Menu option | Functionality |
|---|---|
| 1. Add a New Task | Collects title and description, validates both, asks for a category, assigns a unique ID, and sets status to Pending. |
| 2. Display All Tasks | Displays ID, title, description, category, and status, or a message when the list is empty. |
| 3. Search for a Task | Searches by numeric task ID or a title (case-insensitive partial matching). |
| 4. Update Task Status | Validates the ID and changes the status to Pending or Completed. |
| 5. Delete a Task | Deletes a task by ID and confirms the result. |
| 6. Display Tasks by Category | Displays only tasks in the selected category. |
| 7. Count Tasks | Displays total, pending, and completed task counts. |
| 8. Exit | Ends the application. |

**Allowed categories:** `Study`, `Work`, `Personal`, `Health`  
**Allowed statuses:** `Pending`, `Completed`

> **Data scope:** Program 1 stores tasks in a Python list while the application is running. The assignment does not require permanent file/database storage; tasks are reset when the program is closed.

### 2. `task_summary_analyzer.py` — Task Summary and Progress Analyzer

This is a separate program that asks how many tasks should be analyzed, then collects each task's title, category, and status. It stores the records in a list of dictionaries and independently generates a report containing:

- Total number of tasks.
- Number of completed tasks and pending tasks.
- Number of tasks in each category.
- Completion percentage, calculated as completed tasks divided by total tasks multiplied by 100.
- Lists of pending tasks and completed tasks.
- A valid zero-task report with a 0.0% completion rate.

Program 2 does not import, read, or rely on Program 1's task list.

## Python Concepts Used

| Python concept | Application in this project |
|---|---|
| Variables and data types | Store task IDs, titles, descriptions, categories, statuses, counts, and percentages. |
| Input and output | `input()` collects information and `print()` displays menus, task details, and reports. |
| Conditional statements | `if`, `elif`, and `else` validate choices and handle different task states. |
| Loops | `while` keeps menus and validation prompts active; `for` processes tasks and report categories. |
| Functions and parameters | Reusable functions separate task creation, searching, display, validation, and reporting. |
| Return values | Validation and lookup functions return selected options, counts, or matching tasks. |
| Local and global scope | Task functions use local variables; Program 1's task list and next ID are shared application state, with the ID counter updated using `global`. |
| String handling | `.strip()`, `.casefold()`, and `.title()` normalize and compare user-entered text. |
| Lists and list operations | Store task records and use `.append()`, `.remove()`, and `len()`. |
| Tuples | Define fixed category and status options. |
| Searching and filtering | Find tasks by ID/title and filter task records by category/status. |
| Input validation and error handling | Reject empty text, invalid options, invalid IDs, negative counts, and non-integer counts. `try`/`except` handles invalid numeric input. |
| Formatted output | f-strings format task details, menu choices, category counts, and report percentages. |

## How to Run Both Programs

### Requirements

- Python 3.9 or newer.
- A terminal / command prompt.
- No third-party Python packages are required.

### Download or clone the repository

```bash
git clone https://github.com/seharsiddique1507/python-cli-task-manager.git
cd python-cli-task-manager
```

### Run Program 1

```bash
python task_manager.py
```

On some systems, use `python3 task_manager.py` instead.

### Run Program 2

```bash
python task_summary_analyzer.py
```

On some systems, use `python3 task_summary_analyzer.py` instead.

Run each command separately. Both programs have their own `main()` function and their own input flow.

## Sample Input and Output

### Program 1 — Sample session

**Sample input sequence:**

```text
1
Prepare Python assignment
Complete functions and test cases
1
2
7
8
```

The choices mean: Add a task → enter title → enter description → choose Study → Display all tasks → Count tasks → Exit.

**Representative output:**

```text
Task added successfully. Your task ID is 1.

--- All Tasks ---
Task ID:     1
Title:       Prepare Python assignment
Description: Complete functions and test cases
Category:    Study
Status:      Pending

--- Task Counts ---
Total tasks:     1
Pending tasks:   1
Completed tasks: 0

Thank you for using the CLI Task Manager. Goodbye!
```

### Program 2 — Sample session

**Sample input sequence:**

```text
2
Prepare Python assignment
1
2
Review lecture notes
1
1
```

The choices mean: Analyze 2 tasks; first task is Study / Completed; second task is Study / Pending.

**Representative report:**

```text
TASK SUMMARY & PROGRESS REPORT
Total number of tasks:       2
Completed tasks:             1
Pending tasks:               1
Task completion percentage:  50.0%

Tasks in Each Category:
  Study      2
  Work       0
  Personal   0
  Health     0

Pending Tasks:
  1. Review lecture notes (Study)

Completed Tasks:
  1. Prepare Python assignment (Study)
```

## Program Screenshots

The following terminal captures were generated from actual executions of the programs in this repository. They show representative successful runs, not mock application screens.

### Program 1 — Task Manager

![Program 1 terminal screenshot](assets/screenshots/program1-task-manager.png)

### Program 2 — Summary and Progress Analyzer

![Program 2 terminal screenshot](assets/screenshots/program2-summary-analyzer.png)

## Unit Cases & Test Cases with Test Results

Both programs were executed with automated input sequences and output assertions during preparation of this repository. The table records the observed results from those executions (**28 of 28 test scenarios passed**). Re-run the commands in the **Verification** section if you make changes.

**Result meaning:** Pass = the program produced the expected behavior in the executed test; Fail = the expected behavior was not observed.

### Program 1 — `task_manager.py`

| Test ID | Test scenario / input | Expected result | Actual result | Status |
|---|---|---|---|---|
| TM-01 | Add a valid task | Task is added with a unique ID and Pending status. | Task added; ID 1 and Pending status displayed. | PASS |
| TM-02 | Enter an empty title, then a valid title | Empty title is rejected and input is requested again. | Empty-input warning displayed; task creation continued after valid input. | PASS |
| TM-03 | Enter an empty description, then a valid description | Empty description is rejected and input is requested again. | Empty-input warning displayed; task creation continued after valid input. | PASS |
| TM-04 | Enter an invalid category choice, then a valid choice | Invalid category is rejected; valid category is accepted. | Invalid-selection warning displayed; valid category accepted. | PASS |
| TM-05 | Display tasks when the list is empty | “No tasks available.” is displayed. | Empty-list message displayed. | PASS |
| TM-06 | Search for an existing task by ID | Matching task details are displayed. | Matching task details displayed. | PASS |
| TM-07 | Search for a non-existing task | “Task not found.” is displayed. | Not-found message displayed. | PASS |
| TM-08 | Update an existing task to Completed | Task status changes to Completed. | Updated-status confirmation displayed. | PASS |
| TM-09 | Delete an existing task | Task is removed and confirmation is displayed. | Deletion confirmation displayed. | PASS |
| TM-10 | Enter an unavailable task ID for deletion | No task is deleted; an error message is displayed. | Task-ID-not-found message displayed. | PASS |
| TM-11 | Enter an invalid menu option | Application displays a warning and continues. | Invalid-menu warning displayed; menu continued. | PASS |
| TM-12 | Select Exit | Application ends with a goodbye message. | Goodbye message displayed; process ended. | PASS |
| TM-13 | Filter a category with matching tasks | Only tasks in that category are displayed. | Matching category task displayed. | PASS |
| TM-14 | Count an empty task list | Total, pending, and completed counts are all zero. | All three counts displayed as 0. | PASS |
| TM-15 | Search for an existing task by title | Matching task details are displayed. | Matching task details displayed using case-insensitive title search. | PASS |
| TM-16 | Update using an unavailable task ID | No task is changed; an error message is displayed. | Task-ID-not-found message displayed. | PASS |
| TM-17 | Enter an invalid status selection, then a valid status | Invalid status is rejected and a valid status is accepted. | Invalid-selection warning displayed; task updated to Completed. | PASS |

### Program 2 — `task_summary_analyzer.py`

| Test ID | Test scenario / input | Expected result | Actual result | Status |
|---|---|---|---|---|
| SA-01 | Enter multiple valid tasks | All task records are collected and included in the report. | Both records appeared in the report. | PASS |
| SA-02 | Enter zero tasks | Report displays zero tasks and 0.0% completion. | Zero totals and 0.0% displayed. | PASS |
| SA-03 | Enter an empty title, then a valid title | Empty title is rejected; input is requested again. | Empty-title warning displayed; valid title accepted. | PASS |
| SA-04 | Enter an invalid category, then a valid category | Invalid category is rejected. | Invalid-selection warning displayed; valid category accepted. | PASS |
| SA-05 | Enter an invalid status, then a valid status | Invalid status is rejected. | Invalid-selection warning displayed; valid status accepted. | PASS |
| SA-06 | Analyze only completed tasks | Completion percentage is 100.0%; pending list says None. | 100.0% displayed; pending list showed None. | PASS |
| SA-07 | Analyze only pending tasks | Completion percentage is 0.0%; completed list says None. | 0.0% displayed; completed list showed None. | PASS |
| SA-08 | Analyze a mixture of completed and pending tasks | Counts and percentage match the input. | 1 completed, 1 pending, and 50.0% displayed. | PASS |
| SA-09 | Enter multiple tasks in the same category | Category count includes every task in that category. | Study category count displayed as 2. | PASS |
| SA-10 | Enter a non-numeric task count, then a valid count | Invalid count is rejected and re-prompted. | Numeric-input warning displayed; valid count accepted. | PASS |
| SA-11 | Enter a negative task count, then zero | Negative count is rejected; zero is accepted. | Negative-count warning displayed; zero-task report generated. | PASS |

### Verification

From the repository directory, run:

```bash
python -m py_compile task_manager.py task_summary_analyzer.py
python task_manager.py
python task_summary_analyzer.py
```

The compile command checks Python syntax. The interactive commands allow manual verification of the menu and data-entry flows. The test results above were executed against the submitted program versions; if you edit the code, run the tests again before updating the results.

## GitHub Repository Structure

```text
python-cli-task-manager/
│
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
└── assets/
    ├── cli-task-manager-banner.gif
    └── screenshots/
        ├── program1-task-manager.png
        └── program2-summary-analyzer.png
```

## Author Details

- **GitHub Username:** `seharsiddique1507`
- **GitHub Repository URL:** https://github.com/seharsiddique1507/python-cli-task-manager
- **Email Address:** `seharsiddique15@gmail.com` 

---

<div align="center">
  **Project Studio: CLI Task Manager**  
  Built with Python · Two independent programs · Documented and tested
</div>
