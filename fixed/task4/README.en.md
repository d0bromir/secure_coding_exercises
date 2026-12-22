```
Task 4 — Unsafe Deserialization (pickle)
Idea: Load arbitrary Python objects using pickle.loads and possibly call obj.run().
Vulnerability: Pickle can execute arbitrary code during deserialization.
Exploit: Provide a class whose __reduce__/run() executes something.
Fix:
    • Replace pickle with JSON (or another safe format),
    • Use a restricted deserialization allowlist (complex and rarely justified).
Acceptance criteria:
    • In vulnerable, a pickle_pwn marker is created in temp.
    • In fixed, there is no RCE; attempting to read pickle data from a JSON file results in an error/no marker.
Common pitfalls:
    • Hard-coding /tmp/... does not work on Windows (use tempfile.gettempdir()).
    • Leaving the vulnerability in fixed (forgetting to change the format).
Hints:
    • Hint 1: “Which is safe: pickle or JSON, and why?”
    • Hint 2: “What does ‘code execution on deserialization’ mean?”
    • Hint 3: “Where is the file physically written/read?”
Extension: Sign/bind the data (HMAC) if integrity is required.
```
