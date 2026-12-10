# Mess-Khata Management System

A full-stack web application for student mess/flat meal accounting in Bangladesh.

**SQAT alignment:** Category A (real-life/community problem) · Technology Option A (Web) · Team size up to 3 · Concept 20% · System Specification 20% · Test Plan 60%.

## What it does

- Admin and member login with role-based access
- Member registration and member management
- Daily breakfast/lunch/dinner preference; past dates are locked
- Grocery/bazaar expense recording
- Member payment recording (Cash, bKash, Nagad, Bank)
- Weekly menu management
- Member requests with admin approval/rejection
- Monthly report: total grocery, total meals, meal rate, member cost, paid and due
- Search, validation, CSRF protection, hashed passwords, SQL-injection-safe queries and XSS escaping
- JSON health and monthly-summary API endpoints

## Technology

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python 3 standard-library WSGI application |
| Database | SQLite (`mess_khata.db`, created automatically) |
| Automated tests | pytest |
| Browser tests | Selenium + Chrome |

The application itself needs **no pip packages**. Only the tests need pytest/Selenium.

## Run on Windows (VS Code)

1. Install Python 3.11 or newer and tick **Add Python to PATH**.
2. Extract the ZIP and open the `mess-khata-web` folder in VS Code.
3. Open **Terminal → New Terminal** and run:

```powershell
py app.py
```

4. Open this address in Chrome:

```text
http://127.0.0.1:5000
```

5. Stop the server with `Ctrl+C` in the terminal.

### Demo accounts

| Role | Email | Password |
|---|---|---|
| Admin | `admin@messkhata.test` | `Admin@123` |
| Member | `member@messkhata.test` | `Member@123` |

Change/remove demo accounts before any real deployment.

## Run automated tests

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest tests -v
```

Expected: **31 passed** (TC01–TC30 plus the zero-meal calculation check).

HTML report:

```powershell
python -m pytest tests -v --html=report.html --self-contained-html
```

## Run Selenium browser tests

Keep the app running in one terminal (`py app.py`). In a second terminal:

```powershell
.venv\Scripts\Activate.ps1
$env:HEADLESS="0"
python -m pytest selenium_tests -v
```

`HEADLESS=0` shows Chrome. Use `HEADLESS=1` to run without showing the browser.

## Project structure

```text
mess-khata-web/
├── app.py
├── static/
│   ├── style.css
│   └── app.js
├── tests/
│   ├── conftest.py
│   └── test_app.py
├── selenium_tests/
│   ├── conftest.py
│   └── test_selenium_mess_khata.py
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SELENIUM_GUIDE.md
│   ├── SQAT_REPORT_DRAFT.md
│   ├── SUBMISSION_CHECKLIST.md
│   ├── TEST_CASES.md
│   ├── TEST_CASES_DETAILED.md
│   └── TEST_EVIDENCE_GUIDE.md
├── evidence/
│   ├── app-screenshots/
│   ├── code-screenshots/
│   └── terminal/
├── tools/
│   └── capture_screenshots.py
├── .github/workflows/ci.yml
├── Dockerfile
├── requirements.txt
├── requirements-dev.txt
├── RUN_GUIDE_BANGLA.md
└── README.md
```

## Reset demo data

Stop the app, delete `mess_khata.db`, then run `py app.py` again. A fresh database with demo data will be created.

## Troubleshooting

- **`py` is not recognized:** reinstall Python with “Add Python to PATH”, then reopen VS Code.
- **Port 5000 is busy:** run `$env:PORT="5001"; py app.py` and open `http://127.0.0.1:5001`.
- **Activation is blocked in PowerShell:** run `Set-ExecutionPolicy -Scope Process Bypass`, then activate again.
- **Selenium cannot find Chrome/driver:** install/update Google Chrome; Selenium Manager downloads the matching driver.
- **Login page does not open:** confirm the terminal still shows the server running and use `127.0.0.1`, not a phone browser with `localhost`.

## Upload to GitHub

```powershell
git init
git add .
git commit -m "Initial commit: Mess-Khata full-stack app with Selenium tests"
git branch -M main
git remote add origin https://github.com/NafisRaiyanGH/mess-khata.git
git push -u origin main
```

The `.gitignore` keeps `.venv`, the SQLite database, caches and screenshots out of the repository. GitHub Actions CI (`.github/workflows/ci.yml`) runs the automated test suite on every push and pull request.

## Architecture

See `docs/ARCHITECTURE.md`. In short: HTML/CSS/JavaScript frontend, dependency-free Python WSGI backend, SQLite database, role-based access control, PBKDF2 password hashing, CSRF protection and parameterized SQL.

## License

MIT — see `LICENSE`.
