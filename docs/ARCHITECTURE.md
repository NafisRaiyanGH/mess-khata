# Architecture

```text
Browser (HTML/CSS/JavaScript)
        | HTTP forms, session cookie, CSRF token
Python WSGI backend (app.py, standard library only)
        | parameterized SQL
SQLite database (mess_khata.db, auto-created)
```

- Roles: admin and member, enforced server-side on every route.
- Passwords: PBKDF2-HMAC-SHA256 with per-user salt.
- Sessions: HttpOnly SameSite=Lax cookie, 8-hour expiry.
- Meal rate = total grocery cost / total meals; due = member cost - paid.
- Tests: `tests/` automated system tests, `selenium_tests/` real-browser tests.
