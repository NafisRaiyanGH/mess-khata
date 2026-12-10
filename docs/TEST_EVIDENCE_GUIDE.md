# Test Run and Evidence Guide

Sir-ke report-e dekhate hobe: **code, terminal stats/output, ar project app-er screenshot**. Ei guide onujayi sajale sob evidence ready hobe.

## Evidence folder structure

```text
evidence/
├── terminal/
│   ├── 01_pytest_tests_output.png
│   ├── 02_pytest_html_report.png
│   ├── 03_selenium_output.png
│   └── 04_coverage_output.png
├── app-screenshots/
│   ├── Fig01_Login_Page.png
│   ├── Fig02_Register_Page.png
│   └── ... Fig11_Member_Dashboard.png
└── code-screenshots/
    ├── 01_app_py.png
    ├── 02_test_app_py.png
    └── 03_selenium_test_py.png
```

## Step 1: Environment ready koro

VS Code terminal-e:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

## Step 2: Automated test run koro (terminal stats)

```powershell
python -m pytest tests -v
```

Terminal-e proti test-er naam, PASS/FAIL ar sheshe total result dekhabe, jemon `31 passed in 7.42s`.

Screenshot neyar age terminal window boro kore nao. Windows-e `Win + Shift + S` diye terminal output-er screenshot niye `evidence/terminal/01_pytest_tests_output.png` naam-e save koro.

## Step 3: HTML test report banao

```powershell
python -m pytest tests -v --html=evidence/terminal/pytest-report.html --self-contained-html
```

`pytest-report.html` Chrome-e khule summary page-er screenshot nao: `02_pytest_html_report.png`.

## Step 4: Coverage stats banao (optional, kintu bhalo evidence)

```powershell
python -m pytest tests --cov=app --cov-report=term-missing
```

Coverage percentage shoho terminal screenshot nao: `04_coverage_output.png`.

## Step 5: Selenium browser test run koro

Terminal 1-e website chalao:

```powershell
py app.py
```

Terminal 2-te Selenium test chalao:

```powershell
.venv\Scripts\Activate.ps1
$env:HEADLESS="0"
python -m pytest selenium_tests -v
```

Chrome nije nije khule test korbe. Shesh hole terminal output-er screenshot nao: `03_selenium_output.png`.

Ekta matro test case chalate chaile:

```powershell
python -m pytest selenium_tests -v -k TC03
```

## Step 6: App-er sob page-er screenshot nao

App chalano obosthay arekta terminal-e:

```powershell
.venv\Scripts\Activate.ps1
py tools/capture_screenshots.py
```

Login, Register, Admin Dashboard, Members, Meals, Groceries, Payments, Menu, Requests, Monthly Report ar Member Dashboard — mot 11 ta screenshot `evidence/app-screenshots/` folder-e save hobe.

## Step 7: Code-er screenshot nao

VS Code-e ei file-gulo khule screenshot nao:

- `app.py` — backend, database ar monthly calculation ongsho
- `tests/test_app.py` — automated test case
- `selenium_tests/test_selenium_mess_khata.py` — Selenium browser test
- `static/style.css` — frontend design (optional)

File Explorer-e project folder structure-er-o ekta screenshot nio.

## Step 8: Report-e evidence sajao

- **Section 4.3 System Interface:** app screenshot-gulo Fig 1, Fig 2... caption shoho
- **Section 6.2 Test Tools:** Selenium/pytest terminal output screenshot
- **Section 7 Test Cases:** detailed test case table, Actual Result ar Status puron kore
- **Appendix / Test Evidence:** code screenshot, HTML report screenshot, coverage stats, failed-test screenshot (jodi thake)

## Mone rakho

- Screenshot-e jeno password ba personal information na thake. Demo account use koro.
- Test fail korle lukabe na — defect log-e likhe, fix kore, retest result dekhabe.
- Actual Result ar Status nijer run-er result diye puron korbe.
