# VS Code theke Mess-Khata run korar guide

Ei project-e **PHP, MySQL ba XAMPP lagbe na**. Eta Python full-stack web app; database SQLite, ja prothom run-e nijei toiri hoye jabe.

## 1. VS Code-e folder kholo

ZIP extract kore `mess-khata-web` folder-ta VS Code diye open koro.

## 2. Environment banao

VS Code-e **Terminal → New Terminal** khule ek ek kore chalao:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

Terminal-er shurute `(.venv)` dekhale environment active hoyeche.

PowerShell activation block korle age chalao:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.venv\Scripts\Activate.ps1
```

## 3. Website run koro

```powershell
py app.py
```

Tarpor Chrome-e kholo:

```text
http://127.0.0.1:5000
```

Demo login:

```text
Admin:  admin@messkhata.test / Admin@123
Member: member@messkhata.test / Member@123
```

Server bondho korte terminal-e `Ctrl+C` chap dao.

## 4. Automated test chalao

App bondho thakleo ei test cholbe:

```powershell
python -m pytest tests -v
```

Expected result: **31 passed**.

## 5. Selenium browser test chalao

Prothom terminal-e app chalao:

```powershell
py app.py
```

VS Code-e arekta terminal khule environment active kore chalao:

```powershell
.venv\Scripts\Activate.ps1
$env:HEADLESS="0"
python -m pytest selenium_tests -v
```

Chrome nije nije khule login, dashboard, meals ar report page test korbe.

## 6. Report-er file-gulo

- `docs/SQAT_REPORT_DRAFT.md` — teacher-er template onujayi sajano report draft
- `docs/TEST_CASES_DETAILED.md` — TC01–TC30, sample report-er moto detailed format-e
- `docs/TEST_CASES.md` — short test-case table
- `docs/SUBMISSION_CHECKLIST.md` — submission-er age final check

## 7. Data reset

Demo data notun kore banate chaile app bondho kore `mess_khata.db` file delete kore abar `py app.py` chalao.
