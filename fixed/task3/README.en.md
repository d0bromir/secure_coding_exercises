```
Task 3 — OS Command Injection
Idea: A shell command (for example, tar) is constructed by concatenating strings.
Vulnerability: os.system(f"tar -czf {out} {pattern}").
Exploit: Insert metacharacters into pattern: file.txt; echo VULN > <temp>/pwn_marker.
Fix:
    • Use subprocess.run([...]) with a list of arguments and no shell,
    • Validate parameters (glob pattern; allow only permitted characters).
Acceptance criteria:
    • In vulnerable, pwn_marker is created in the temporary directory.
    • In fixed, no marker appears and the archive is created correctly.
Common pitfalls:
    • Using shell=True or os.system, which creates openings.
    • Hard-coding /tmp (does not exist on Windows)—use tempfile.gettempdir().
Hints:
    • Hint 1: “Can the shell interpret the argument as a command?”
    • Hint 2: “What is the difference between subprocess.run(['tar', ...]) and os.system?”
    • Hint 3: “Where is the temporary directory on Windows?”
Extension: Allowlist file extensions; reject characters such as ;, &, ||, |.
```
