# Selenium Testing Guide — Mess-Khata

Mess-Khata is a full-stack web application:

```text
Browser (HTML/CSS/JavaScript)
        ↓ HTTP forms, cookies, redirects
Python backend (app.py)
        ↓ SQL queries
SQLite database (mess_khata.db)
```

Selenium tests the complete system through a real Chrome browser, exactly like a user.

## Why this app is Selenium-friendly

- Every form field has a stable `name` attribute.
- Important buttons have stable `data-testid` attributes, so tests do not break when button text or CSS changes.
- Demo admin/member accounts are seeded automatically.
- Success and error messages are visible on screen for assertions.
- Role-based pages make positive, negative and authorization tests easy.
- A fresh database can be created by deleting `mess_khata.db` and restarting the app.
- Failed Selenium tests save a screenshot in `selenium_tests/screenshots/`.

## Stable locators

| Element | Locator |
|---|---|
| Login button | `[data-testid='login-submit']` |
| Register button | `[data-testid='register-submit']` |
| Add member button | `[data-testid='add-member-submit']` |
| Save meals button | `[data-testid='save-meals-submit']` |
| Add grocery button | `[data-testid='add-grocery-submit']` |
| Record payment button | `[data-testid='record-payment-submit']` |
| Save menu button | `[data-testid='save-menu-submit']` |
| Submit request button | `[data-testid='submit-request-submit']` |
| Report navigation | `[data-testid='nav-report']` |
| Email/password/date/amount fields | `By.NAME` with the field name |

## Run Selenium tests

Terminal 1 — run the website:

```powershell
.venv\Scripts\Activate.ps1
py app.py
```

Terminal 2 — run browser tests visibly:

```powershell
.venv\Scripts\Activate.ps1
$env:HEADLESS="0"
python -m pytest selenium_tests -v
```

Run only one test case:

```powershell
python -m pytest selenium_tests -v -k TC03
```

Run without showing Chrome:

```powershell
$env:HEADLESS="1"
python -m pytest selenium_tests -v
```

HTML report:

```powershell
python -m pytest selenium_tests -v --html=selenium-report.html --self-contained-html
```

## Selenium coverage

The Selenium suite contains 30 browser tests mapped to the report test cases:
TC01–TC30, one browser test for every report test case.


## Write your own Selenium test case

Pattern: **open page → enter data → click → assert visible result**.

```python
def test_TC31_member_can_open_menu(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/menu")
    assert "Weekly Menu" in driver.page_source
    assert "Friday" in driver.page_source
```

Good test-case ideas to add yourself:

1. Member searches a grocery item that does not exist.
2. Admin searches a member by email.
3. Member opens payments and sees only own payments.
4. Admin opens requests and approves the newest request.
5. Member tries to open report for a previous month.
6. Registration with an invalid email format.
7. Login, logout, then browser Back button.
8. Meal-off day: save a future date with no meal ticked.

For each new automated test, add a matching detailed row/table in `TEST_CASES_DETAILED.md` with steps, data, expected result, actual result and status.
