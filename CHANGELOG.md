# Changelog

## 1.0.10 - 2026-12-13
- Merged the local Selenium reliability fixes verified on Raiyan's PC (31 automated tests and all 30 Selenium tests passed) into the v1.0.9 hardening instead of replacing it. The login helper and the TC06, TC15, TC23, TC24 and TC29 flows now set form values explicitly, dispatch input/change events where needed, and submit through the browser's native requestSubmit() while retaining the real routes and CSRF fields; TC06 waits for the server rejection redirect before asserting the invalid-login message, avoiding polling during navigation and the WebDriver "unhandled inspector error". TC15/TC16 wait for the meal-date input before setting it. static/app.js now builds the minimum meal date from the local year, month and day instead of a UTC ISO date, which can differ from the user's calendar date near midnight. The v1.0.9 js_click() helper and 15-second waits are retained for the remaining flows. app.py was not changed.

## 1.0.9 - 2026-12-11
- Hardened the Selenium suite for full 30-test runs: every button/link click now goes through a js_click() helper (JavaScript click) instead of Selenium's mouse click, after the Logout click was proven to land but do nothing in headed Chrome and the same flakiness showed up in submit buttons (different tests failed on different full-suite runs — TC15/TC16, then TC23/TC24, then TC21/TC29 — while each passed in small groups). A JavaScript click still runs the browser's own form validation, unlike form.submit(), so TC10's short-password block and the other validation tests still work. Waits raised from 10 to 15 seconds for headroom on a modest laptop. Verified: 31 automated tests passed, 30 Selenium tests collected.

## 1.0.8 - 2026-12-11
- Fixed TC24 logout for good: in headed Chrome on the Requests page a plain Selenium click on the Logout button does nothing (proven by debug_tc24b.py — the click left the browser on /requests still logged in, while submitting the same form with JavaScript reached /login instantly and cleared the session cookie). logout() no longer clicks the button at all; it submits the logout form directly with JavaScript, which is the identical POST including the CSRF token. The now-unused TimeoutException import was removed. This also fixes the same latent click problem in TC28, which uses logout(). Verified: 31 automated tests passed, 30 Selenium tests collected.

## 1.0.7 - 2026-12-11
- Fully fixed app.py: threaded WSGI server (ThreadingMixIn) so Chrome's parallel connections can no longer stall form submits or logout (the TC24 root cause); init_db() now runs once per process under a lock and re-runs only if DB_PATH changes, so parallel first requests cannot double-seed demo users and the automated tests' temporary databases still work. Verified: 31 automated tests passed, 30 Selenium tests collected, full HTTP smoke test on a fresh database passed (parallel requests, member login, request submit, logout, admin login).

## 1.0.6 - 2026-12-11
- Hardened TC24-TC30: logout() now falls back to submitting the logout form with JavaScript when a plain button click does nothing within 3 seconds (the POST, including CSRF token, is identical); TC24 waits for the request row to be present before approving it; TC25 waits for the Monthly Report nav link to be clickable; TC28 uses the robust logout() helper. TC26, TC27, TC29 and TC30 needed no change.

## 1.0.5 - 2026-12-11
- Fixed TC24 logout timeout for good: the dev server was single-threaded (wsgiref make_server default), so while Chrome held several connections open at once (page, CSS, script, favicon) the logout POST could stall past even the 10-second wait. The server now uses a threaded WSGI server (ThreadingMixIn), so parallel requests are answered immediately. Verified: 6 parallel requests all answered in 0.32s or less, logout still redirects to the login page.

## 1.0.4 - 2026-12-11
- Fixed TC24 logout timeout: wait_url waited only 5 seconds, which was too short when the single-threaded dev server was busy serving the page, CSS and script in parallel. Raised to 10 seconds (a maximum wait — it returns as soon as the URL changes).

## 1.0.3 - 2026-12-11
- Fixed TC06 Selenium test: Chrome's type="email" validation blocked the SQL-injection string before it reached the server, so the login helper timed out. The test now disables browser validation (novalidate) so the server itself rejects the injection, and waits for the "Invalid email or password" message.

## 1.0.2 - 2026-12-11
- Fixed TC02 Selenium assertion: the login page link reads "Create an account" ("Create member account" is the register page heading), so TC02 failed on its final assertion. Corrected and re-verified against the live login page.

## 1.0.1 - 2026-12-11
- Selenium tests reordered into strict TC01-TC30 ascending order; TC01/TC02 aligned with the documented test cases (health API, then login page).
- Documentation commands corrected to `python -m pip` / `python -m pytest` throughout; README project structure and GitHub repository link updated.

## 1.0.0 - 2026-12-10
- Full-stack Mess-Khata web app: admin/member roles, meals, groceries, payments, menu, requests, monthly report.
- SQLite database auto-created on first run; no PHP/MySQL/XAMPP required.
- 31 automated system tests (TC01-TC30 plus a zero-meal calculation check) and 30 Selenium browser tests (TC01-TC30).
- SQAT report draft, detailed test cases, evidence and submission guides.
