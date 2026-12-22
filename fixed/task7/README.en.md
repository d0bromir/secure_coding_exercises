```
Task 7 — Horizontal Privilege Escalation / IDOR
Idea: An API reads data for uid but checks only whether “someone is logged in” (e.g., via X-User-ID), not whether that is the same user.
Vulnerability: Anyone can submit someone else's uid and receive their data.
Exploit: GET /user/1/data with X-User-ID: 2 returns user 1's data.
Fix:
    • Match the requester to the resource: if X-User-ID != uid → 403.
Acceptance criteria:
    • In vulnerable, you can obtain someone else's data with an incorrect header.
    • In fixed, this is denied (403).
Common pitfalls:
    • Checking only that a header/token exists, not that it matches the resource.
    • Forgetting to return a meaningful status code (403, not 200/401).
Hints:
    • Hint 1: “What is the difference between ‘authentication’ and ‘authorization’?”
    • Hint 2: “Who should be allowed to read /user/{uid}?”
    • Hint 3: “How can you validate that the requester is the same user?”
Extension: Roles/ACL; token scoping.
```
