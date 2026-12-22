```
Task 8 — Sensitive data in logs
Idea: Passwords/tokens end up in logs (path in a shared temp directory).
Vulnerability: The password is logged in plaintext, and the log path may be shared.
Fix:
    • Mask sensitive data: log *** instead of the password,
    • Write to per-user temp (tempfile.gettempdir()),
    • Configure the level/rotation/permissions.
Acceptance criteria:
    • In vulnerable, the password appears in the log after login (vuln8.log).
    • In fixed, the password is absent; only a masked value appears.
Common pitfalls:
    • Hard-coding /tmp or C:\tmp breaks on other OSs.
    • More than one handler causes duplicates.
Hints:
    • Hint 1: “Should you log passwords at all?”
    • Hint 2: “What is the correct temp directory on Windows?”
    • Hint 3: “How do you add a FileHandler with encoding?”
Extension: Redact/mask PII; centralize logs with secure configuration.
```
