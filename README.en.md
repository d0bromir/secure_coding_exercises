# Student Instructions — Setup, Workflow, and Branch Naming

These instructions will help you set up your work environment, work on the exercises, run tests locally, and submit your solution so that CI (GitHub Actions) can evaluate it automatically.

> Open Windows PowerShell as an administrator and run setup-class-windows.ps1 to install everything needed.
> Fork/clone the repository and work from the `vulnerable` branch.
> Create a branch named `student_<name>_fixed` (or `student_<id>_fixed`).
> Fix the vulnerabilities in `fixed/taskN/`.
> Run the tests locally and open a PR to the main repository (or your fork).
> CI will report whether the vulnerabilities have been removed.

---

## 1. Learning materials and exercises

* **[INTRODUCTION.md](INTRODUCTION.en.md)** — introduction for the **2026/2027** academic year: secure coding principles,
  OWASP Top 10:2025, STRIDE threat modeling, AI agents and attacks through MCP and skills,
  post-quantum cryptography, supply-chain attacks, and new regulations. Read it before attempting the exercises.
* [archive/2025-2026/INTRODUCTION.md](archive/2025-2026/INTRODUCTION.en.md) — the 2025/2026 edition (archived).

| No. | Exercise |
| -- | ------ |
| 1  | [SQL injection in login](vulnerable/task1/README.en.md) |
| 2  | [Reflected XSS (Flask)](vulnerable/task2/README.en.md) |
| 3  | [OS command injection](vulnerable/task3/README.en.md) |
| 4  | [Unsafe deserialization (pickle)](vulnerable/task4/README.en.md) |
| 5  | [Cryptography: ECB vs. AEAD (AES-GCM)](vulnerable/task5/README.en.md) |
| 6  | [TOCTOU in file operations](vulnerable/task6/README.en.md) |
| 7  | [IDOR / horizontal privilege escalation](vulnerable/task7/README.en.md) |
| 8  | [Sensitive data in logs](vulnerable/task8/README.en.md) |
| 9  | [Format string vulnerability (C)](vulnerable/task9/README.en.md) |
| 10 | [Dependency hygiene](vulnerable/task10/README.en.md) |
| 11 | 🆕 [STRIDE: threat modeling for the “E-journal”](vulnerable/task11/README.en.md) |

The mapping of each exercise to STRIDE, OWASP Top 10:2025, and CWE is in the [table in the introduction](INTRODUCTION.en.md#tasks).

> **Exercise 11 is different.** In addition to fixes in `fixed/task11/app.py` (one vulnerability for each letter
> S, T, R, I, D, E), complete a threat model in `fixed/task11/THREAT_MODEL.md`: a DFD with trust boundaries
> and STRIDE tables, including one for an AI assistant with MCP tools and skills. Create the model
> **before** opening the tests. `tests/task11/test_vuln_threat_model.py` checks only its structure—the instructor
> evaluates its content in the Pull Request.

---

## 2. Repository contents

* `INTRODUCTION.md` — the theory/introduction for the current academic year; `archive/` — previous editions.
* `vulnerable/taskN/` — vulnerable version (source code) and `README.md` describing the exercise.
* `fixed/taskN/` — where you make your fixes (by default it contains an example “fixed” version; your task is to modify or replace it).
* `tests/taskN/` — exercise tests: `test_functional.py` (core functionality) and `test_vuln.py` (the vulnerability).
* `.github/workflows/` — GitHub Actions workflow: CI runs the tests.

---

## 3. Recommended workflow

1. **Fork & clone (recommended)**

   * Fork the main repository to your GitHub account
   (if you are taking the course, you may work directly in the repository provided by the instructor, as directed).
   * Clone:

     ```
     git clone https://github.com/<your-username>/secure_coding_exercises.git
     cd secure_coding_exercises
     ```

2. **Create a virtual environment and install dependencies**

   ```
   python -m venv .venv
   .venv\Scripts\activate
   python.exe -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Always start from the `vulnerable` branch**

   ```
   git checkout vulnerable        # if it does not exist, create/select a branch as instructed by the instructor
   git pull origin vulnerable
   ```

4. **Create your student branch (example)**

   * Format: `student_<name>_fixed` (e.g., `student_alex_fixed` or `student_12345_fixed`).

   ```
   git checkout -b student_alex_fixed
   ```

   Work on this branch and make commits.

5. **Where to make changes**

   * Fixes must be in `fixed/taskN/...`. For example, to fix SQLi (task1),
   change `fixed/task1/app.py` so that tests show the vulnerability has been removed.
   * **Do not modify the tests** (`tests/`)—CI uses them to validate solutions.

6. **Run tests locally often**

   * Tests for the exercise you are working on (e.g., exercise 1):

     ```
     pytest tests/task1
     ```

   * All tests:

     ```
     pytest -q tests/*
     ```

     `pytest.ini` stops at the first failing test (`--maxfail=1`). For a full report, add `--maxfail=1000`.

   * Expected behavior:
     * Functional tests pass for both `vulnerable` and `fixed` (they check core functionality).
     * Tests in `test_vuln.py` **without** `fixed` in their name pass for `vulnerable/`—they demonstrate that the vulnerability exists.
     * Tests **with** `fixed` in their name check `fixed/taskN/` and pass only after you fix the vulnerability.
       They are expected to fail beforehand.

7. **Commit and push**

   ```
   # example
   git commit -m "Fix: task1 SQL injection by parameterized queries"
   git push origin student_alex_fixed
   ```

8. **Open a Pull Request (PR)**

   * On GitHub, create a PR from your `student_<name>_fixed` branch (fork) to the main repository's `main`
   (or to the instructor/course maintainer, as directed).

---

## 4. Branch naming (very important)

* **Strict rule for automatic grading** (recommended):

  * `student_<normalized_name>_fixed` — CI will treat this as **fixed** (it expects vulnerabilities to be removed).
  * Examples: `student_john_fixed`, `student_12345_fixed`.

---

## 5. Common issues and troubleshooting

* **A test with `fixed` in its name fails on your branch** — you may not have fixed the vulnerability, may have fixed it in `vulnerable/` instead of `fixed/`, or the test may check another file/function. Read `tests/taskN/test_vuln.py` carefully.
* **Exercise 11: `test_vuln_threat_model.py` fails** — `fixed/task11/THREAT_MODEL.md` may still contain `TODO`, the DFD may lack a trust boundary (`subgraph`), or the STRIDE column may contain Cyrillic letters (Т, Е) instead of Latin ones. The test message identifies the issue.
* **Functional tests fail** — stop and fix the functionality before running vulnerability tests.
* **CI is red even though you solved your exercise** — CI runs tests for all exercises, and tests with `fixed` in their name for unsolved exercises are expected to fail. Check the “Run pytest” step's log to see whether failures include tests for your exercise; “Print test stats” shows the total.
* **Local differences (different package versions)** — use a virtual environment and `requirements.txt`. If you have problems with a particular library, ask the instructor/assistant.

---

## 6. Safety tips

* Tests may create temporary files under `/tmp`—this is normal. Do not send exploits to public systems. All dangerous operations are isolated for educational purposes.
* If using your own machine, do not give CI or the tests permissions you do not want them to have—use a container/Docker if unsure.

---

## 7. Example — quick session (minimum commands)

```bash
# 1. Clone
git clone https://github.com/<your-username>/secure_coding_exercises.git
cd secure_coding_exercises

# 2. Virtual environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Start from vulnerable
git checkout vulnerable

# 4. Create your branch
git checkout -b student_<yourname>_fixed

# 5. Fix the required files in fixed/taskN/
# 6. Run tests locally
pytest -q tests/*

# 7. Push and open a PR
git commit -m "Fix task1: parameterize SQL queries"
git push origin student_<yourname>_fixed
# Then create a PR through GitHub
```

---

## 8. Questions

* Propose a commit message template (e.g., `Fix(task1): prevent SQL injection by parameterized queries`).
* If something in CI seems wrong, include the Actions logs in the PR and notify an assistant/instructor.
* You may add your own unit tests under `tests/` (good practice), but **do not modify** existing tests in `tests/taskN/`
(they are used for grading).

---
