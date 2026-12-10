# Mess-Khata Detailed Test Cases

Project Name: Mess-Khata Management System  
Test Plan ID: TP_MessKhata_1.0  
Test Designed by: [Student name]  
Test Designed date: [Date]  
Test Executed by: [Student name]  
Test Execution date: [Fill after running on your PC]

Fill Actual Result and Status from your own execution. Automated equivalents are in `tests/test_app.py`; browser equivalents for all 30 cases (TC01-TC30, in order) are in `selenium_tests/test_selenium_mess_khata.py`.

## TC01: Verify health API returns OK

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC01 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | API |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Verify health API returns OK |
| Description | Checks that the running application reports a healthy status through its JSON health endpoint. |
| Precondition | Application server is running. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open /api/health<br>2. Read the JSON response | URL: /api/health | HTTP 200 and status = ok | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No data is changed.

## TC02: Verify login page loads

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC02 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Login |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify login page loads |
| Description | Checks that the shared login page shows the required fields. |
| Precondition | Application server is running and user is logged out. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open the login page<br>2. Check email field, password field and Login button | URL: /login | Mess-Khata title, email, password and Login button are visible | [Fill after execution] | [Pass/Fail] |

**Post Condition:** User remains logged out.

## TC03: Login with valid admin email and password

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC03 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Login |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Login with valid admin email and password |
| Description | Verifies the main admin login path and dashboard redirection. |
| Precondition | Demo admin account exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open login page<br>2. Enter admin email<br>3. Enter correct password<br>4. Click Login | admin@messkhata.test / Admin@123 | Admin dashboard opens with monthly summary | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Admin session is active.

## TC04: Login with valid member email and password

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC04 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Login |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Login with valid member email and password |
| Description | Verifies the main member login path and member dashboard. |
| Precondition | Demo member account exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open login page<br>2. Enter member email<br>3. Enter correct password<br>4. Click Login | member@messkhata.test / Member@123 | Member dashboard opens | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Member session is active.

## TC05: Login with incorrect password

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC05 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Login |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Login with incorrect password |
| Description | Negative test: a wrong password must be rejected without revealing account details. |
| Precondition | Admin account exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open login page<br>2. Enter admin email<br>3. Enter wrong password<br>4. Click Login | admin@messkhata.test / Wrong@123 | Invalid email or password message; no dashboard access | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No session is created.

## TC06: Verify SQL injection does not bypass login

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC06 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Security |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify SQL injection does not bypass login |
| Description | Security test for parameterized database queries. |
| Precondition | Application is running. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open login page<br>2. Enter SQL injection text as email<br>3. Enter same text as password<br>4. Click Login | ' OR '1'='1 | Login is rejected; dashboard does not open | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No session is created and database is unchanged.

## TC07: Verify protected page redirects to login

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC07 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Authorization |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify protected page redirects to login |
| Description | Checks that unauthenticated users cannot open protected pages. |
| Precondition | User is logged out. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open /dashboard directly<br>2. Observe redirection | URL: /dashboard | User is redirected to login with a message | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Protected data is not shown.

## TC08: Register a new member with valid information

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC08 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Registration |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Register a new member with valid information |
| Description | Verifies account creation, password hashing and later login. |
| Precondition | Email is not already registered. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open register page<br>2. Enter name, unique email, phone and password<br>3. Click Register<br>4. Login with the new account | New Student / new@messkhata.test / Student@123 | Account created and login succeeds | [Fill after execution] | [Pass/Fail] |

**Post Condition:** New member record exists with hashed password.

## TC09: Register with an already registered email

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC09 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | Registration |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Register with an already registered email |
| Description | Negative test for unique-email rule. |
| Precondition | Member demo account already exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open register page<br>2. Enter existing member email<br>3. Fill other fields validly<br>4. Click Register | member@messkhata.test | Duplicate-email error; no second account | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Exactly one account exists for the email.

## TC10: Register with a password shorter than 8 characters

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC10 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | Registration |
| Test Execution date | [Date] |
| Test Level | Boundary Value Analysis |
| Test Title | Register with a password shorter than 8 characters |
| Description | Boundary test for minimum password length. |
| Precondition | Email is not already registered. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open register page<br>2. Enter valid name and email<br>3. Enter 3-character password<br>4. Click Register | Password: 123 | Password-length validation error | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No account is created.

## TC11: Verify dashboard monthly summary

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC11 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Dashboard |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify dashboard monthly summary |
| Description | Checks that dashboard cards show members, meals, grocery cost and meal rate. |
| Precondition | Admin is logged in and demo data exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open dashboard<br>3. Check summary cards | Current month demo data | Members, meals, grocery cost, meal rate and pending requests are shown | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No data is changed.

## TC12: Search member by name

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC12 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | Members |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Search member by name |
| Description | Verifies member search filters the list correctly. |
| Precondition | User is logged in and Talha exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open Members page<br>2. Search Talha<br>3. Check result list | Search text: Talha | Only matching member is shown | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No data is changed.

## TC13: Admin adds a new member

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC13 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Members |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Admin adds a new member |
| Description | Verifies admin member creation. |
| Precondition | Admin is logged in; email is unique. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open Members<br>3. Fill add-member form<br>4. Click Add member | Added Member / added@messkhata.test / Added@123 | Member added successfully | [Fill after execution] | [Pass/Fail] |

**Post Condition:** New member can login with temporary password.

## TC14: Member tries to add a member

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC14 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Authorization |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Member tries to add a member |
| Description | Verifies role-based access control for member creation. |
| Precondition | Member is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as member<br>2. Submit add-member request<br>3. Check response | Blocked Member / blocked@messkhata.test | Only-admin error; member is not created | [Fill after execution] | [Pass/Fail] |

**Post Condition:** User table is unchanged.

## TC15: Member saves future meal preference

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC15 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Meals |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Member saves future meal preference |
| Description | Verifies breakfast/lunch/dinner selection is stored. |
| Precondition | Member is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as member<br>2. Open Meals<br>3. Select tomorrow<br>4. Tick breakfast and lunch<br>5. Save | Tomorrow; breakfast + lunch | Meal preference saved message | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Meal record is created/updated for that date.

## TC16: Member tries to change a past meal date

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC16 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Meals |
| Test Execution date | [Date] |
| Test Level | Boundary Value Analysis |
| Test Title | Member tries to change a past meal date |
| Description | Boundary/negative test: past meal records are locked. |
| Precondition | Member is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as member<br>2. Open Meals<br>3. Select yesterday<br>4. Tick lunch and save | Yesterday; lunch | Past-date error; record is not changed | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Historical meal data remains unchanged.

## TC17: Admin adds grocery expense

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC17 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Groceries |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Admin adds grocery expense |
| Description | Verifies grocery entry with item, amount, buyer and date. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open Groceries<br>3. Enter item, amount, buyer and date<br>4. Add expense | Test rice / 1500 BDT | Grocery expense added | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Monthly grocery total increases.

## TC18: Admin adds negative grocery amount

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC18 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Groceries |
| Test Execution date | [Date] |
| Test Level | Negative Testing |
| Test Title | Admin adds negative grocery amount |
| Description | Validation test for positive amount rule. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open Groceries<br>2. Enter item and -500 amount<br>3. Submit | Amount: -500 | Positive-amount error; expense not saved | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Grocery total is unchanged.

## TC19: Member tries to add grocery expense

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC19 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Authorization |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Member tries to add grocery expense |
| Description | Verifies only admin can add grocery expenses. |
| Precondition | Member is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as member<br>2. Submit grocery expense request<br>3. Check response | Blocked item / 100 BDT | Only-admin error | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Grocery table is unchanged.

## TC20: Admin records member payment

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC20 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Payments |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Admin records member payment |
| Description | Verifies payment recording with method and date. |
| Precondition | Admin is logged in and member exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open Payments<br>3. Select member<br>4. Enter 1000 BDT and bKash<br>5. Record payment | 1000 BDT / bKash | Payment recorded | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Member paid total increases and due decreases.

## TC21: Admin records zero payment

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC21 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Payments |
| Test Execution date | [Date] |
| Test Level | Boundary Value Analysis |
| Test Title | Admin records zero payment |
| Description | Boundary test: zero is not a valid payment amount. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open Payments<br>2. Select member<br>3. Enter amount 0<br>4. Submit | Amount: 0 | Positive-amount error; payment not saved | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Payment table is unchanged.

## TC22: Admin updates weekly menu

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC22 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | Menu |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Admin updates weekly menu |
| Description | Verifies menu update for a selected day. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open Menu<br>3. Select Friday<br>4. Enter breakfast, lunch, dinner<br>5. Save | Friday: Paratha / Polao / Soup | Menu updated and visible in table | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Members can view the new menu.

## TC23: Member submits a request

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC23 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | Requests |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Member submits a request |
| Description | Verifies request creation with Pending status. |
| Precondition | Member is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as member<br>2. Open Requests<br>3. Enter title and details<br>4. Submit | Extra grocery request / Please buy eggs | Request submitted | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Request appears with Pending status.

## TC24: Admin approves a request

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC24 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | Requests |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Admin approves a request |
| Description | Verifies admin request-status update. |
| Precondition | Admin is logged in and a Pending request exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open Requests<br>3. Select Approved for request<br>4. Click Update | Request ID 1 / Approved | Request status updated | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Request status is Approved.

## TC25: Verify monthly report page and formula

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC25 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Monthly Report |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify monthly report page and formula |
| Description | Checks report totals, meal rate and member due table. |
| Precondition | Admin is logged in and current-month data exists. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open Monthly Report<br>3. Check totals and formula<br>4. Check member rows | Current month | Total grocery, total meals, meal rate, cost, paid and due are shown | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No data is changed.

## TC26: Verify summary API requires login

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC26 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | API Security |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Verify summary API requires login |
| Description | Checks that monthly summary data is not public. |
| Precondition | User is logged out. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Open /api/summary<br>2. Check HTTP status | URL: /api/summary | HTTP 401 login required | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No report data is disclosed.

## TC27: Verify summary API returns monthly report

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC27 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Medium |
| Test Executed by | [Student name] |
| Module Name | API |
| Test Execution date | [Date] |
| Test Level | Integration / System Testing |
| Test Title | Verify summary API returns monthly report |
| Description | Checks JSON report structure for an authenticated user. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open /api/summary<br>3. Check JSON fields | Current month | JSON contains total meals, meal rate and member rows | [Fill after execution] | [Pass/Fail] |

**Post Condition:** No data is changed.

## TC28: Verify logout blocks dashboard access

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC28 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Session |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify logout blocks dashboard access |
| Description | Checks session invalidation after logout. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Click Logout<br>3. Open /dashboard | Admin account | User is redirected to login | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Old session cannot access protected pages.

## TC29: Verify script text is escaped

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC29 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | High |
| Test Executed by | [Student name] |
| Module Name | Security |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify script text is escaped |
| Description | XSS test: user-entered script text must display as text, not execute. |
| Precondition | Member is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as member<br>2. Submit request with script title<br>3. Open Requests list | <script>alert(1)</script> | Text is escaped; no alert runs | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Stored text is displayed safely.

## TC30: Verify unknown page returns 404

| Field | Details |
|---|---|
| Project Name | Mess-Khata Management System |
| Test Case ID | TC30 |
| Test Designed by | [Student name] |
| Test Designed date | [Date] |
| Test Priority (Low/Medium/High) | Low |
| Test Executed by | [Student name] |
| Module Name | Routing |
| Test Execution date | [Date] |
| Test Level | System Testing |
| Test Title | Verify unknown page returns 404 |
| Description | Checks graceful handling of an invalid route. |
| Precondition | Admin is logged in. |

| Test Steps | Test Data | Expected Results | Actual Results | Status (Pass/Fail) |
|---|---|---|---|---|
| 1. Login as admin<br>2. Open /no-such-page | URL: /no-such-page | HTTP 404 page with dashboard link | [Fill after execution] | [Pass/Fail] |

**Post Condition:** Application does not crash.
