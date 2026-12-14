# VoteVault: Class Election System

A modular, console-based Python application built for the **Applied Programming with Python & Git (26BCA1AEC01)** mini-project. VoteVault manages class elections through candidate registration, roll-number duplicate vote prevention, percentage and tie calculation, and text-file result export (`election_results.txt`).

---

## Project Objectives
- Automate classroom candidate registration and vote counting via a simple console interface.
- Prevent duplicate votes by tracking student roll numbers in a Python `set` (`votertracker`).
- Compute candidate vote percentages, detect ties automatically (`Winner = Winner + " & " + name`), and save results to `election_results.txt`.
- Demonstrate modular Python programming, unit testing, Pylint checks, and Git branching/Pull Request workflows.

---

## Features & Functionalities
1. **Candidate Registration (`register_candidates`):** Takes candidate count and names, formats them using `.strip().title()`, and initializes vote counts to `0` in a dictionary.
2. **Vote Tracking (`votetracking`):** Loops continuously until `"END"` is entered, validates roll numbers (`votertracker` set), lists candidates, and increments the chosen candidate's tally.
3. **Results & Tie Handling (`show_results`):** Calculates each candidate's percentage (`round(percentage, 2)`), detects single winners or ties, prints the summary, and writes it to `election_results.txt`.

---

## Python Concepts Implemented (Units I–V)
- **Unit I (Fundamentals):** Variables, `int()` type casting, string concatenation (`+ str(...)`), and console I/O.
- **Unit II (Control Structures):** `while True` voting loop, `for` loops over dictionaries/ranges, and `if / elif / else` validation with `break` and `continue`.
- **Unit III (Functions & Modularity):** Split into `election_core.py` and `main.py` using user-defined functions with parameters and return values.
- **Unit IV (Data Structures, Files & Exceptions):** Dictionary (`candidates`) for vote counts, `set` (`votertracker`) for duplicate roll-number checks, string methods (`.strip()`, `.upper()`, `.title()`), file handling (`open()`, `.write()`, `.close()`), and `try / except ValueError` input validation.
- **Unit V (Version Control with Git):** Collaborative feature branches, commits, Pull Requests, and code reviews on GitHub.

---

## Project Folder Structure
```text
VOTE-VAULT-APP-PROJECT/
├── main.py                  # Entry point that runs the VoteVault election flow
├── election_core.py         # Core functions: register_candidates, votetracking, show_results
├── election_results.txt     # Generated election summary output file
├── ALGORITHM.md             # Step-by-step system algorithm and Mermaid flowchart
├── tests/
│   └── test_votevault.py    # Unit tests covering registration, duplicate votes, ties & zero votes
├── .gitignore               # Python cache exclusions
└── README.md                # Project documentation
```

---

## Instructions to Execute & Test

### 1. Run the Application
```bash
python main.py
```

### 2. Run Automated Unit Tests
```bash
python -m unittest discover -s tests -v
```

### 3. Run Pylint Code Quality Check
```bash
pylint main.py election_core.py
```

---

## Team Members & Responsibilities
| Team Member | Role & Contributions |
| :--- | :--- |
| **Adithyan M D** | Repository Maintainer, core election logic (`register_candidates`, `votetracking`, `show_results`), modular split, and PR merges |
| **Viveck Baderiya** | Unit test suite (`tests/test_votevault.py`), input/edge-case validation, and test execution |
| **Eliazer Bhatra** | Results & tie-handling verification, Pylint static quality check, `README.md` documentation, and presentation slides |
| **Pratyush Gupta** | Duplicate roll-number verification logic (`votertracker`), step-by-step algorithm, and system flowchart (`ALGORITHM.md`) |

---

## GitHub Repository
- **Repository Link:** [[https://github.com/adithyanmd](https://github.com/adithyanmd)
