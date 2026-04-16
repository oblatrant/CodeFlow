# CodeFlow

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey.svg)
![Status](https://img.shields.io/badge/Status-Class%20Demo-orange.svg)

## Overview
CodeFlow is a Python-based automated grading system designed to be a learning management workflow. The system integrates GitHub repositories, automated code evaluation, persistent storage using SQLite, and a terminal-based user interface.

This project is intended as a **classroom demonstration of an automated grading system concept**

---

## Setup Note
This project is designed to work with **GitHub Classroom repositories inside a GitHub Organization**.

- Student repositories are expected to be created under a shared organization
- While an organization is not strictly required for the Python code to run locally, it is required for the intended classroom workflow and GitHub Classroom integration

---

## Features
- GitHub repository integration for student submissions
- Automated grading system based on predefined checks
- SQLite database for storing submissions, grades, and feedback
- Terminal-based user interface using `curses`
- Feedback retrieval system for reviewing past results

---

## Project Structure
- `github_integration.py` - Handles cloning/pulling student repositories and running the grades
- `grade_code.py` - Evaluates student submissions and returns score, output, and test results
- `db.py` - Manages SQLite database creation and stores submissions and grades
- `ui_curses.py` - Provides a terminal-based user interface for interactions

---

## How It Works
1. Student repositories are cloned from GitHub Classroom.
2. Submissions are saved into a SQLite database.
3. Code is executed and evaluated using predefined grading rules.
4. Grades and feedback are stored in the database.
5. Users interact with the system through a terminal UI to submit assignments and view feedback.

---

## How to Run

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd CodeFlow
```
### 2. Run the backend system

This initializes the database and processes student repositories:
```bash
python3 github_integration.py
```
### 3. Run the user interface
```bash
python3 ui_curses.py
```
---

### Database

The system uses SQLite (codeflow.db) to store:

- Student submissions
- Grades
- Feedback history

This allows persistent tracking of student performance across multiple runs.

---

### Notes
- The student_repos/ directory is generated automatically and is not included in the repository.
- The database file is also generated at runtime and should not be manually modified.
- This project is a class demo.
