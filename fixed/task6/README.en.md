```
Task 6 — TOCTOU (time-of-check-to-time-of-use) in file operations
Idea: You check “safety” (e.g., os.path.islink) and then write → between the check and the write, an attacker replaces the target.
Vulnerability: Relying on two separate operations (check → use).
Exploit: Replacing the target between the check and open (a symlink on POSIX, os.replace() on Windows) directs the write to a “bad” file.
Fix:
    • Create atomically without a separate check: os.open(path, O_CREAT|O_WRONLY|O_EXCL), then os.fdopen
      (equivalent: open(path, 'x')). If the path exists—including if replaced by an attacker—
      opening fails (FileExistsError) → fail closed. Contract: create a NEW file; overwriting is not part of it.
    • O_NOFOLLOW blocks symlinks only, not replacement with an ordinary file (os.replace)—it is not sufficient by itself.
    • To overwrite an existing file: temporary file + atomic rename (there is no portable flag against TOCTOU on Windows).
Acceptance criteria (deterministic tests—forced overlap instead of a thread race):
    • In vulnerable, replacement occurs immediately after the check → the write goes to the attacker's file
      (evidence: a “witness” hard link to the same inode).
    • In fixed, the same forced replacement leaves no trace in the attacker's file;
      failure (FileExistsError) is a valid safe outcome.
Common pitfalls:
    • O_NOFOLLOW is unavailable on Windows; on both OSs it does not stop os.replace() from replacing with an ordinary file.
    • Checking (islink/access) before open always leaves a window—rely on the atomicity of open itself.
    • Hard-coding /tmp or C:\tmp breaks on other OSs; tests use tmp_path, and the attack uses a hard link (no symlink permissions needed).
Hints:
    • Hint 1: “What happens between ‘check’ and ‘use’? Who can change the filesystem?”
    • Hint 2: “Can opening itself fail if the path already exists—without a separate check?”
    • Hint 3: “What do O_EXCL and open() mode ‘x’ do? Why are they atomic?”
Extension: Work with directories; temporary files with NamedTemporaryFile + atomic rename; openat2 with RESOLVE_BENEATH (Linux).
```
