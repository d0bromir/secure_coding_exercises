```
Task 9 — C Format String Vulnerability
Idea: printf(argv[1]); instead of printf("%s", argv[1]);
Vulnerability: The attacker supplies format specifiers (%x %x ...), which can read the stack or even lead to RCE (depending on context/platform).
Exploit: Run the compiled application with the argument %x %x %x and observe the output.
Fix:
    • Always provide a format string: printf("%s", argv[1]);.
Acceptance criteria:
    • In vulnerable, output appears even with a format-specifier payload.
    • In fixed, only the input string is displayed; there is no leak.
Common pitfalls:
    • gcc may be unavailable on Windows—the test should be skipped if missing (check shutil.which('gcc')).
    • Relative paths to the .c file (resolved by using absolute paths from the repo root).
Hints:
    • Hint 1: “Why is printf(argv[1]) dangerous?”
    • Hint 2: “What do %x or %n do?”
    • Hint 3: “How can you make the code robust against input changing the format?”
Extension: Add -fstack-protector, ASLR, compiler flags; demonstrate Address Sanitizer (if available).
```
