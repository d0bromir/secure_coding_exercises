```
Task 10 — Dependency hygiene (requirements)
Idea: Check whether dependencies are clearly defined/pinned and how to assess supply-chain risk.
Old versions with vulnerabilities exist: https://app.opencve.io/cve/CVE-2019-1010083
In our tests: Checks for flask==... (a pinned version).
Learning objective: The difference between “floating” and “pinned” versions; what pip-audit/safety are.
Fix/Improvement:
    • Pin key dependencies (for example, flask==3.1.2);
    • Keep requirements.txt synchronized;
    • (Optional) Run an SCA tool and reject vulnerable versions.
Acceptance criteria:
    • The test finds flask== in requirements.txt.
Common pitfalls:
    • Running the test from tests/... → requirements.txt cannot be found. Solution: reference it with a path from the repo root.
Hints:
    • Hint 1: “What does == mean compared with >=?”
    • Hint 2: “How would you check versions for known vulnerabilities?”
    • Hint 3: “When should you update, and when should you freeze versions?”
```
