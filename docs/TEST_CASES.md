# Mess-Khata Test Cases

Project: Mess-Khata Management System  
Test Plan ID: `TP_MessKhata_1.0`  
Test designed by: [Student name]  
Test executed by: [Student name]  
Execution date: [Fill after running on your PC]

> Automated equivalents are in `tests/test_app.py`. Browser equivalents for all 30 cases (TC01-TC30, in order) are in `selenium_tests/test_selenium_mess_khata.py`. Record your own execution date and result; do not copy a result you did not run.

| ID | Module | Priority | Type | Test title / steps | Test data | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|---|
| TC01 | API | Medium | Positive | Open `/api/health` | — | JSON status is `ok` |  |  |
| TC02 | Login | High | Positive | Open login page | — | Email, password and Login button are visible |  |  |
| TC03 | Login | High | Positive | Login as admin | admin@messkhata.test / Admin@123 | Admin dashboard opens |  |  |
| TC04 | Login | High | Positive | Login as member | member@messkhata.test / Member@123 | Member dashboard opens |  |  |
| TC05 | Login | High | Negative | Login with wrong password | Admin email / Wrong@123 | Invalid email or password message |  |  |
| TC06 | Security | High | Negative | Try SQL injection in login | `' OR '1'='1` | Login is not bypassed |  |  |
| TC07 | Access control | High | Negative | Open dashboard without login | — | Redirect to login |  |  |
| TC08 | Registration | High | Positive | Register a new member, then login | New unique email, 8+ character password | Account created and login succeeds |  |  |
| TC09 | Registration | Medium | Negative | Register with an existing email | member@messkhata.test | Duplicate email is rejected |  |  |
| TC10 | Registration | Medium | Boundary | Register with a short password | Password `123` | Password-length error |  |  |
| TC11 | Dashboard | High | Positive | Open dashboard after login | Demo account | Members, meals, grocery, meal rate are shown |  |  |
| TC12 | Members | Medium | Positive | Search members | `Talha` | Only matching member is shown |  |  |
| TC13 | Members | High | Positive | Admin adds a member | Valid name/email/password | Member added successfully |  |  |
| TC14 | Access control | High | Negative | Member tries to add a member | Member account | Only-admin error |  |  |
| TC15 | Meals | High | Positive | Save tomorrow's breakfast and lunch | Tomorrow, 2 meals ticked | Meal preference saved |  |  |
| TC16 | Meals | High | Boundary | Try to change yesterday's meal | Yesterday | Past-date error |  |  |
| TC17 | Groceries | High | Positive | Admin adds grocery expense | Test rice, 1500 BDT | Expense added |  |  |
| TC18 | Groceries | High | Negative | Add negative grocery amount | -500 BDT | Positive-amount error |  |  |
| TC19 | Access control | High | Negative | Member tries to add grocery | Member account | Only-admin error |  |  |
| TC20 | Payments | High | Positive | Admin records member payment | 1000 BDT, bKash | Payment recorded |  |  |
| TC21 | Payments | High | Boundary | Record zero payment | 0 BDT | Positive-amount error |  |  |
| TC22 | Menu | Medium | Positive | Admin updates Friday menu | Paratha / Polao / Soup | Menu updated and visible |  |  |
| TC23 | Requests | Medium | Positive | Member submits a request | Extra grocery request | Request submitted as Pending |  |  |
| TC24 | Requests | Medium | Positive | Admin approves a request | Request ID 1, Approved | Status becomes Approved |  |  |
| TC25 | Report | High | Positive | Open monthly report | Current month | Grocery, meals, meal rate and due table shown |  |  |
| TC26 | API security | High | Negative | Open summary API without login | — | HTTP 401 |  |  |
| TC27 | API | Medium | Positive | Open summary API after login | Admin account | JSON report with meals and meal rate |  |  |
| TC28 | Session | High | Positive | Logout, then open dashboard | Admin account | Redirect to login |  |  |
| TC29 | Security | High | Negative | Submit script text in a request | `<script>alert(1)</script>` | Text is escaped; script does not run |  |  |
| TC30 | Routing | Low | Negative | Open an unknown page | `/no-such-page` | HTTP 404 page |  |  |

## Detailed sample in the teacher's template format

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC03 |
| Test Priority | High |
| Module Name | Login Session |
| Test Title | Verify login with valid admin email and password |
| Description | Test the shared login page and role-based dashboard redirection |
| Precondition | Application is running and the demo admin account exists |
| Test Steps | 1. Open `http://127.0.0.1:5000/login` 2. Enter admin email 3. Enter password 4. Click Login |
| Test Data | `admin@messkhata.test` / `Admin@123` |
| Expected Result | Admin dashboard opens and monthly summary cards are visible |
| Actual Result | [Fill after execution] |
| Status | [Pass/Fail after execution] |
| Postcondition | A secure session cookie is created; admin-only actions are available |

## Defect log template

| Defect ID | Related TC | Severity | Description | Steps to reproduce | Status |
|---|---|---|---|---|---|
| BUG-01 |  | Critical/Major/Minor |  |  | Open/Fixed/Retested |

## Test summary template

| Item | Count |
|---|---:|
| Total test cases | 30 |
| Executed |  |
| Passed |  |
| Failed |  |
| Blocked |  |
| Pass percentage |  |
