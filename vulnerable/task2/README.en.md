```
Task 2 — Reflected XSS (Flask)
Idea: The application returns HTML containing unsanitized user input.
Vulnerability: render_template_string("<...> %s ..." % q) or an incorrect template.
Exploit: ?q=<script>alert(1)</script> is reflected directly.
Fix:
    • Render through a Jinja template with auto-escaping enabled (render_template('search.html', q=q)),
    • or sanitize/encode the output.
Acceptance criteria:
    • In vulnerable, the response contains <script>.
    • In fixed, <script> is absent/escaped.
Common pitfalls:
    • Rendering with render_template_string without |e (escape).
    • Creating a template but not providing a valid template_folder (path handling on Windows).
Hints:
    • Hint 1: “What does Jinja auto-escaping do?”
    • Hint 2: “Which is safer: render_template or render_template_string?”
    • Hint 3: “Try a valid HTML injection, then eliminate it.”
Extension: Content Security Policy (CSP), X-Content-Type-Options, X-XSS-Protection (legacy) headers.
```
