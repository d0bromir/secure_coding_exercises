```
Task 1 — SQL Injection (authentication)
Idea: User/password input is inserted directly into an SQL query using string concatenation.
Vulnerability: SELECT ... WHERE username='%s' AND password='%s'.
Exploit: The username includes an injection that “comments out” the password.
    • Example payload (works):
username: ' OR '1'='1' --
password: x
(Note: the space after -- is important in many DBMSs.)
    • Expected effect: Log in without knowing the password.
Fix: Parameterized queries/placeholders:
SELECT id FROM users WHERE username=? AND password=? (sqlite), e.g. cursor.execute(sql, (u,p)).
Acceptance criteria (tests):
    • Functional: valid user/pass → success.
    • Vulnerability: the payload above → success (in vulnerable).
    • Fix: the payload → failure (in fixed).
Common pitfalls:
    • Using format()/f-strings instead of parameterization.
    • Omitting the -- comment → AND has higher precedence than OR → the exploit does not work.
Hints:
    • Hint 1: “Why doesn't "' OR '1'='1" always bypass the password? Think about AND/OR precedence.”
    • Hint 2: “How can you make the query ignore the password check? Think about an SQL comment.”
    • Hint 3: “What is the difference between ? and string concatenation in sqlite3?”
Extension: Log errors without exposing SQL; use least-privilege database accounts.
```
