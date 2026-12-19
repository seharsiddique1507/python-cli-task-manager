
<div align="center">

<img src="assets/cli-task-manager-banner.gif" alt="CLI Task Manager Banner" width="100%">

#  Python CLI Task Manager TaskFlow

### Organize Tasks • Track Progress • Stay Productive

![Python](https://img.shields.io/badge/Python-3.9%2B-142D4E?style=for-the-badge&logo=python&logoColor=38BDF8)
![CLI](https://img.shields.io/badge/Interface-Command_Line-24476B?style=for-the-badge)
![Project](https://img.shields.io/badge/Project-Completed-0B1F3A?style=for-the-badge)

---

### 🚀 Explore Project
[![🌐 Live Preview](https://img.shields.io/badge/🌐_Live_Preview-FF8C32?style=for-the-badge)](https://seharsiddique1507.github.io/python-cli-task-manager/)

[![Overview](https://img.shields.io/badge/✨_Overview-142D4E?style=for-the-badge)](#project-overview)
[![Programs](https://img.shields.io/badge/🐍_Programs-24476B?style=for-the-badge)](#description-of-both-programs)
[![Requirements](https://img.shields.io/badge/⚙️_Requirements-0B1F3A?style=for-the-badge)](#requirements)
[![Screenshots](https://img.shields.io/badge/🖥️_Screenshots-3776AB?style=for-the-badge)](#program-screenshots)
[![Testing](https://img.shields.io/badge/🧪_Testing-142D4E?style=for-the-badge)](#unit-cases--test-cases-with-test-results)

</div>

---

![Overview](https://img.shields.io/badge/PROJECT_OVERVIEW-142D4E?style=flat-square)

## 📌 Project Overview

The CLI Task Manager is a command-line application that helps users organize and manage daily tasks.

It supports adding tasks, viewing all tasks, searching by task ID or title, updating task status, deleting tasks, filtering tasks by category, counting tasks, and generating task progress summaries.

This repository contains **two separate and independently executable Python programs.**

### ✨ Main Features

<table>
<tr>
<td width="50%">

### 🔹 Task Management

- Add new tasks
- View all tasks
- Search tasks by ID or title
- Update task status
- Delete tasks

</td>
<td width="50%">

### 🔹 Task Analysis

- Filter tasks by category
- Count pending tasks
- Count completed tasks
- Generate progress reports
- Calculate completion percentage

</td>
</tr>
</table>

![Programs](https://img.shields.io/badge/PROGRAMS-142D4E?style=flat-square)

##  Description of Both Programs

### 1. `task_manager.py`

An interactive menu-based task management application.

| Option | Function |
|---|---|
| 1 | Add a New Task |
| 2 | Display All Tasks |
| 3 | Search for a Task |
| 4 | Update Task Status |
| 5 | Delete a Task |
| 6 | Display Tasks by Category |
| 7 | Count Tasks |
| 8 | Exit |

**Categories:** Study, Work, Personal, Health

**Statuses:** Pending, Completed

### 2. `task_summary_analyzer.py`

A separate task analysis program that collects task information and generates a summary report.

- Total number of tasks
- Completed and pending tasks
- Category-wise task count
- Completion percentage
- Pending tasks list
- Completed tasks list

![Concepts](https://img.shields.io/badge/PYTHON_CONCEPTS-24476B?style=flat-square)

## 📚 Python Concepts Used

| Concept | Application |
|---|---|
| Variables and Data Types | Store task information |
| Input and Output | Collect and display data |
| Conditional Statements | Handle menu options |
| Loops | Repeat menus and process records |
| Functions | Organize program operations |
| Lists | Store tasks |
| Dictionaries | Represent individual tasks |
| Tuples | Define fixed categories and statuses |
| String Methods | Validate and format input |
| Searching | Find tasks by ID or title |
| Filtering | Display tasks by category |
| Exception Handling | Handle invalid numeric input |
| f-Strings | Format output |

![Requirements](https://img.shields.io/badge/SETUP_&_RUN-142D4E?style=flat-square)

## ⚙️ Requirements

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.9%2B-142D4E?style=for-the-badge&logo=python)](https://www.python.org/downloads/)
[![VS Code](https://img.shields.io/badge/Editor-VS_Code-24476B?style=for-the-badge&logo=visualstudiocode)](https://code.visualstudio.com/)
[![Dependencies](https://img.shields.io/badge/External_Libraries-None-0B1F3A?style=for-the-badge)](#requirements)

</div>

- Python 3.9 or newer recommended
- VS Code or another Python-compatible editor
- No external libraries required

## ▶️ How to Run Both Programs

### Clone Repository

```bash
git clone https://github.com/seharsiddique1507/python-cli-task-manager.git
cd python-cli-task-manager
```

### Run Program 1

```bash
python task_manager.py
```

### Run Program 2

```bash
python task_summary_analyzer.py
```

![Examples](https://img.shields.io/badge/SAMPLE_INPUT_&_OUTPUT-24476B?style=flat-square)

## 💻 Sample Input and Output

### Program 1

```text
========== TASK MANAGER ==========

1. Add Task
2. Display All Tasks
3. Search Task
4. Update Task Status
5. Delete Task
6. Display Tasks by Category
7. Count Tasks
8. Exit

Enter your choice: 1
Enter task title: Study Python
Enter task description: Complete Python assignment
Enter task category: Study

Task added successfully!
Task ID: 1
Status: Pending
```

### Program 2

```text
========== TASK SUMMARY REPORT ==========

Total Tasks: 2
Completed Tasks: 1
Pending Tasks: 1

Completion Percentage: 50.0%

Pending Tasks:
- Review lecture notes

Completed Tasks:
- Study Python
```

![Screenshots](https://img.shields.io/badge/SCREENSHOTS-3776AB?style=flat-square)

## 🖥️ Program Screenshots

### Program 1 — CLI Task Manager

![Task Manager Screenshot](assets/screenshots/program1-task-manager.png)

### Program 2 — Summary Analyzer

![Summary Analyzer Screenshot](assets/screenshots/program2-summary-analyzer.png)

![Testing](https://img.shields.io/badge/TESTING_&_RESULTS-142D4E?style=flat-square)

## 🧪 Unit Cases & Test Cases with Test Results
---

## 🧪 Automated Testing with Pytest

This project uses **Pytest**, a Python testing framework, to verify the functionality, input validation, task management operations, and task summary calculations of both programs.

### ⚙️ Testing Framework

| Tool | Purpose |
|---|---|
| Python 3.13 | Programming Language |
| Pytest | Automated Testing Framework |
| Monkeypatch | Mocking user input |
| Capsys | Capturing program output |

### 📦 Install Pytest

```bash
pip install pytest

## 🧪 CLI Task Manager – Test Cases

| **Test ID** | **Scenario** | **Expected Result** | **Test Result** |
| ----------- | ------------ | ------------------- | --------------- |
| TM-01 | Add valid task | Task added successfully | Pass |
| TM-02 | Empty title | Validation message | Pass |
| TM-03 | Empty description | Validation message | Pass |
| TM-04 | Invalid category | Re-prompt user | Pass |
| TM-05 | Display empty list | Empty-list message | Pass |
| TM-06 | Search valid ID | Task details displayed | Pass |
| TM-07 | Search invalid ID | Task not found | Pass |
| TM-08 | Update task status | Status changed successfully | Pass |
| TM-09 | Delete existing task | Task deleted successfully | Pass |
| TM-10 | Invalid menu choice | Error message displayed | Pass |

## 🧪 Task Summary Analyzer – Test Cases

| **Test ID** | **Scenario** | **Expected Result** | **Test Result** |
| ----------- | ------------ | ------------------- | ----------------|
| SA-01 | Collect valid tasks | Report generated successfully | pass |
| SA-02 | Zero tasks entered | Zero-count report displayed | pass |
| SA-03 | Invalid category | Re-prompt user | pass |
| SA-04 | Invalid status | Re-prompt user | pass |
| SA-05 | All tasks completed | 100% completion percentage | pass |
| SA-06 | All tasks pending | 100% pending percentage | pass |
| SA-07 | Mix of completed and pending tasks | Correct counts and percentages | pass |
| SA-08 | Invalid task count | Validation message and re-prompt | pass |
| SA-09 | Category-wise task summary | Correct category-wise report | pass |
| SA-10 | Display total task count | Correct total number of tasks displayed | pass |



![Repository](https://img.shields.io/badge/REPOSITORY_STRUCTURE-24476B?style=flat-square)

## 📂 Repository Structure

```text
python-cli-task-manager/
│
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
│
└── assets/
    ├── cli-task-manager-banner.gif
    └── screenshots/
        ├── program1-task-manager.png
        └── program2-summary-analyzer.png
```

![Author](https://img.shields.io/badge/AUTHOR-142D4E?style=flat-square)

## 👩‍💻 Author Details

- **GitHub:** [seharsiddique1507](https://github.com/seharsiddique1507)
- **Repository:** https://github.com/seharsiddique1507/python-cli-task-manager
- **Email:** seharsiddique15@gmail.com

---

<div align="center">

![Built With Python](https://img.shields.io/badge/BUILT_WITH-PYTHON-142D4E?style=for-the-badge&logo=python&logoColor=38BDF8)

### 💙 Project Studio: CLI Task Manager

**Two Independent Programs • Python • Task Management**

</div>
