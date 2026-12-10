# Software Test Plan for Mess-Khata Management System

American International University-Bangladesh (AIUB)  
Department of Computer Science  
Faculty of Science & Technology (FST)  
Fall 26-27

Section: [A/B]  
Software Quality Assurance and Testing

## Project Title

**Mess-Khata Management System: A Web-Based Meal, Grocery, Payment and Monthly Accounting System for Student Messes**

A Report Submitted By

| SN | Student Name | Student ID |
|---|---|---|
| 1 | [Name] | [ID] |
| 2 | [Name] | [ID] |
| 3 | [Name] | [ID] |

### Checked by Industry Personnel (Optional)

Name: [Only if actually reviewed]  
Designation: [QA Lead / Senior QA]  
Company: [Company]  
Sign: [Real signature]  
Date: [Date]

> Do not fill the industry section unless an experienced QA Lead/Senior QA actually reviewed the project during development. If nobody is available, skip it and inform the teacher, as instructed in the guideline.

Version: 1.0  
Prepared by: [Team names]  
Organization: American International University-Bangladesh  
Date created: [Date]

## Revision History

| Revision | Date | Updated by | Update comments |
|---|---|---|---|
| 0.1 | [Date] | [Name] | First draft: concept and requirements |
| 0.2 | [Date] | [Name] | Test cases and testing approach added |
| 1.0 | [Date] | [Name] | Final review before submission |

# 1. Test Plan Identifier

`TP_MessKhata_1.0`

# 2. References

1. SQAT Project Guidelines, Fall 26-27, AIUB.
2. SQAT Test Plan Project Template, Fall 26-27, AIUB.
3. Industry Visit Recommendation Letter, AIUB.
4. Mess-Khata source code and README.
5. Mess-Khata test cases (`docs/TEST_CASES.md`).
6. pytest and Selenium documentation.

# 3. Introduction

## 3.1 Background to the Problem

Many university students in Bangladesh live in a mess or shared flat and eat from a common kitchen. Meal counts, bazaar/grocery expenses and monthly payments are commonly recorded in a paper khata, a spreadsheet, or scattered chat messages. This creates recurring problems:

- A member forgets to record a meal or records it after the monthly calculation.
- Grocery receipts and buyer information are lost.
- The meal rate is calculated manually, so arithmetic mistakes create disputes.
- Members cannot easily verify how much they paid or how much due remains.
- The mess manager carries most of the accounting burden.

The root cause is the absence of one shared, role-based record where meals, grocery expenses and payments are entered once and the monthly calculation is generated automatically.

**Target audience:** university students living in messes/shared flats, mess managers, and small residential groups that share a kitchen.

**Research evidence to collect before submission:** ask at least 15 mess/flat students these questions and add the real summary (number of responses and percentages) to this section. Do not invent survey results.

1. How do you currently record meals and bazaar expenses?
2. How often does a meal-count or bill dispute happen?
3. Can every member verify the monthly calculation?
4. Which is hardest: meal tracking, grocery records, payments, or due calculation?
5. Would you use a web system for monthly mess accounting?

## 3.2 Solution to the Problem

Mess-Khata is a web application where an admin/manager and members use the same system with different permissions. Members update their meal preferences, view the menu, submit requests and check payments/report. The admin manages members, grocery expenses, payments, menu and request approval. At month end, the system calculates:

```text
Meal rate = Total grocery cost / Total meals
Member cost = Member meals x Meal rate
Due = Member cost - Amount paid
```

Existing alternatives include paper khata, spreadsheets and generic expense-splitting apps. Paper and spreadsheets depend on manual calculation and one person's record. Generic expense apps split bills but do not model breakfast/lunch/dinner counts, meal-off requests, weekly menus and meal-rate accounting together. Mess-Khata is designed specifically for that workflow.

# 4. Requirement Specification

## 4.1 System Features (Functional Requirements)

### 1. Authentication and Access Control — Priority: High
Precondition: The user has a registered account.

- 1.1 The system shall allow a user to login with email and password.
- 1.2 The system shall reject an invalid email/password combination.
- 1.3 The system shall redirect an unauthenticated user from protected pages to login.
- 1.4 The system shall allow logout and invalidate the session.
- 1.5 The system shall restrict admin-only actions to admin users.

### 2. Registration and Member Management — Priority: High
Precondition: Admin is logged in for member creation; registration is public.

- 2.1 A new member shall be able to register with name, unique email, phone and password.
- 2.2 The system shall reject duplicate email addresses.
- 2.3 The system shall reject passwords shorter than 8 characters.
- 2.4 The admin shall be able to add a member.
- 2.5 Users shall be able to search members by name or email.

### 3. Meal Management — Priority: High
Precondition: Member is logged in.

- 3.1 A member shall be able to select breakfast, lunch and dinner for a date.
- 3.2 A member shall be able to save a full meal-off day by selecting no meals.
- 3.3 The system shall prevent changing meal records for past dates.
- 3.4 The admin shall be able to view all members' meal records.
- 3.5 A member shall be able to view only their own meal records.

### 4. Grocery Management — Priority: High
Precondition: Admin is logged in for data entry.

- 4.1 The admin shall be able to add grocery item, amount, buyer, date and note.
- 4.2 The system shall reject zero or negative grocery amounts.
- 4.3 Users shall be able to search grocery records by item.

### 5. Payment Management — Priority: High
Precondition: Admin is logged in for recording payment.

- 5.1 The admin shall be able to record a member payment with amount, date and method.
- 5.2 The system shall reject zero or negative payment amounts.
- 5.3 A member shall be able to view their own payment history.

### 6. Menu Management — Priority: Medium
Precondition: Admin is logged in for menu update.

- 6.1 Users shall be able to view the weekly menu.
- 6.2 The admin shall be able to update breakfast, lunch and dinner for each day.

### 7. Request Management — Priority: Medium
Precondition: User is logged in.

- 7.1 A member shall be able to submit a request with title and details.
- 7.2 A new request shall have Pending status.
- 7.3 The admin shall be able to approve or reject a request.

### 8. Monthly Report — Priority: High
Precondition: Meal, grocery and payment records exist for the selected month.

- 8.1 The system shall calculate total grocery cost for a month.
- 8.2 The system shall calculate total meals for a month.
- 8.3 The system shall calculate meal rate without dividing by zero.
- 8.4 The system shall show each member's meals, cost, paid amount and due.

## 4.2 System Quality Attributes (Non-Functional Requirements)

### 1. Security — Priority: High
- 1.1 Passwords shall be stored as salted hashes, never as plain text.
- 1.2 Database queries shall use parameters to prevent SQL injection.
- 1.3 User-entered text shall be escaped before display to prevent XSS.
- 1.4 State-changing forms shall use CSRF tokens.

### 2. Usability — Priority: High
- 2.1 A trained member shall be able to update one day's meals within one minute.
- 2.2 The interface shall remain usable on a mobile-width browser.

### 3. Performance — Priority: Medium
- 3.1 Normal pages shall load within 2 seconds on a local network with demo-scale data.
- 3.2 Monthly report generation shall complete within 2 seconds for up to 50 members.

### 4. Reliability — Priority: High
- 4.1 Invalid input shall show an error without corrupting existing records.
- 4.2 A month with zero meals shall show meal rate 0 instead of crashing.

### 5. Maintainability — Priority: Medium
- 5.1 Business calculation shall be separated into a testable monthly-report function.
- 5.2 Automated tests shall cover the main functional and security requirements.

### 6. Portability — Priority: Medium
- 6.1 The application shall run on Windows with Python 3.11+ without a separate database server.

## 4.3 System Interface

Add screenshots of the working application in this order:

1. Login page
2. Admin dashboard
3. Member dashboard
4. Meal preference page
5. Grocery page
6. Payment page
7. Weekly menu
8. Requests page
9. Monthly report

Caption each screenshot with the user role and the main action available on that screen.

## 4.4 Project Requirements

### Development estimate

| Activity | Estimated time |
|---|---:|
| Requirement analysis and concept | 3 days |
| UI and database design | 3 days |
| Backend and frontend development | 10 days |
| Test design and automated tests | 5 days |
| Bug fixing and report writing | 4 days |
| Final review and submission preparation | 2 days |
| **Total** | **27 days** |

### Indicative first-year budget if deployed for real users

| Item | Cost (BDT) |
|---|---:|
| Domain (1 year) | 1,500 |
| Cloud hosting (12 x 800) | 9,600 |
| UI/UX refinement | 20,000 |
| Development and QA effort | 60,000 |
| Maintenance and support | 24,000 |
| Contingency | 10,000 |
| **Total** | **125,100** |

### Environment

- Development: Windows, VS Code, Python 3.11+, Chrome
- Database: SQLite for the student version; PostgreSQL/MySQL recommended for multi-mess production use
- Testing: pytest, Selenium, Chrome
- Team: maximum 3 students, as required by the guideline

# 5. Features Not to Be Tested

- Third-party payment services such as bKash, Nagad or bank APIs; the system only records the payment method and amount.
- Email, SMS or push-notification delivery services.
- Internet Service Provider and home-network performance.
- Every personal phone, tablet, operating system and browser version.
- External grocery-shop, bank or university databases.
- Future features not included in this version, such as a native mobile app, online payment gateway and multi-mess tenancy.

# 6. Testing Approach

## 6.1 Testing Levels

Testing for Mess-Khata will consist of unit, integration/system and acceptance testing. Because the team has at most three students and a fixed submission date, there will be no separate full-time tester. One team member will act as test lead, coordinate testing and record results; every member will test work they did not solely implement where practical.

**Unit testing** will be done by the developer for calculation and validation logic, especially monthly meal-rate calculation, amount validation, date validation, email validation and password checking. Before a feature enters system testing, the developer must show the test list, sample output and defects found/fixed.

**Integration/system testing** will test the complete application together: browser interface, Python backend, session handling and SQLite database. Automated pytest system tests cover TC01–TC30. All 30 cases are also automated as Selenium browser tests (TC01-TC30, in order). The full suite will be re-run after every major change to detect regressions. A feature enters system testing only after its critical defects are fixed. It may have at most two major defects if a workaround exists and testing is not blocked.

**Acceptance testing** will be done by real mess/flat students. They will register/login, update meals, view menu and payments, submit a request and check the monthly report. Their feedback on clarity of the meal-rate and due calculation will be recorded. Acceptance is complete when users can finish the main tasks without critical or major defects.

## 6.2 Test Tools

- **Selenium WebDriver (Python bindings)** will automate real-browser functional tests in Google Chrome: opening pages, filling forms, clicking buttons and checking visible results.
- **pytest** will run unit, integration/system and Selenium tests and report pass/fail/skip for each case.
- **pytest-html** will produce an HTML test report for evidence.
- **Google Chrome** is the target browser. Selenium Manager downloads the matching ChromeDriver automatically.
- **Visual Studio Code** will be used to write and run application and test code.
- **Git and GitHub** will be used for version control of source code, tests and documents.
- **Local test environment:** the application runs at `http://127.0.0.1:5000` with a local SQLite database. Automated system tests use a temporary database, so real/demo data is not changed. Selenium tests use demo accounts.
- **Test evidence:** pytest console/HTML reports, monthly-report screenshots, interface screenshots and failure screenshots saved by the Selenium fixture.

## 6.3 Meetings

The team will hold a short test review twice a week during development and daily during the final week if needed. Each meeting will check completed test cases, open defects, blocked items and the next priority. Industry-personnel feedback meetings, if arranged, will be recorded with screenshots for online meetings or signed minutes for physical meetings.

# 7. Test Cases / Test Items

Thirty test cases (TC01–TC30) are specified in `docs/TEST_CASES_DETAILED.md` in the same detailed format as the teacher's template: project name, designer, test case ID, design date, priority, executor, module, execution date, test level, title, description, precondition, steps, test data, expected result, actual result, status and postcondition.

Coverage summary:

| Area | Test cases |
|---|---|
| Health, login, session and access control | TC01–TC07, TC28 |
| Registration and member management | TC08–TC14 |
| Meal management | TC15–TC16 |
| Grocery and payment validation | TC17–TC21 |
| Menu and requests | TC22–TC24 |
| Monthly report and API | TC25–TC27 |
| Security and routing | TC06, TC26, TC29–TC30 |

# 8. Item Pass/Fail Criteria

A single test case passes when the actual result matches the expected result. It fails when the result differs, an error/crash occurs, or the test cannot be completed because of a defect.

The test process is complete when all of the following are true:

- At least **95%** of executed test cases pass.
- **100% of High-priority test cases pass.**
- There are **no open critical defects**.
- There are no more than **two open major defects**, each with a documented workaround.
- Security cases TC06, TC07, TC14, TC19, TC26 and TC29 pass.
- Acceptance users can login, update meals, submit a request and understand the monthly report without critical or major problems.

When the team leader/test lead and, if available, the industry reviewer agree these criteria are met, the project is accepted for submission.

# 9. Test Deliverables

- Test plan (this document)
- Detailed test case specification (TC01–TC30)
- Automated pytest system-test scripts
- Automated Selenium browser-test scripts
- Unit-test evidence and sample outputs
- Test run reports (pytest console and HTML report)
- Interface screenshots and failed-test screenshots
- Defect log and defect summary
- Acceptance-test feedback notes
- Final test summary report
- Industry meeting proof, only if industry review actually took place

# 10. Staffing and Training Needs

The project does not require a full-time tester. One team member will act as test lead from the beginning, join requirement reviews, prepare test cases and coordinate execution. During system and acceptance testing, the test lead will spend more time on testing. If the test lead is unavailable, another member will take over. Each developer remains responsible for unit testing their own work.

Training needed:

- Team members need basic training in pytest, Selenium WebDriver, Chrome headless/headed execution, reading failure screenshots and using Git/GitHub without overwriting each other's work.
- Acceptance users need a short introduction covering registration, login, meal update, request submission and monthly-report reading.
- If an industry QA reviewer is involved, the team needs to prepare a short demo, test summary and specific questions before each meeting.

# 11. Responsibilities

| Activity | Member 1 | Member 2 | Member 3 / Test Lead |
|---|---|---|---|
| Requirement and concept | Responsible | Support | Review |
| Frontend interface | Responsible | Support | Test |
| Backend and database | Support | Responsible | Test |
| Test plan and test cases | Support | Support | Responsible |
| Automated tests | Support | Support | Responsible |
| Defect fixing | Responsible for own module | Responsible for own module | Retest |
| Acceptance feedback | Support | Support | Responsible |
| Final report and submission | Support | Support | Responsible |

Replace Member 1/2/3 with real names. If the team has only two members, redistribute the test-lead duties explicitly instead of leaving them unassigned.

# 12. Testing Schedule

| Date | Activity | Output |
|---|---|---|
| 11–13 Dec 2026 | Confirm team, topic, category and platform; collect user research | Concept and survey summary |
| 14–20 Dec 2026 | Finalize requirements, interface and database | Requirement specification and screenshots |
| 21–23 Dec 2026 | Write detailed test cases TC01–TC30 | Test case document |
| 24–27 Dec 2026 | Run unit/system tests and fix defects | Test report and defect log |
| 28–30 Dec 2026 | Selenium tests and acceptance feedback | Browser-test evidence |
| 31 Dec 2026–2 Jan 2027 | Industry feedback if available; final corrections | Review proof or skip note |
| 3 Jan 2027 | Print/bind final report and verify every section | Submission copy |
| 4 Jan 2027 | Buffer day / early submission attempt | Submitted or ready |
| 5 Jan 2027, 10:00 AM | Final deadline, all members present | Project submitted |

**Important:** recreate this schedule in a project-management tool such as ClickUp, Trello or Microsoft Project and insert its screenshot/export here. The guideline says not to make the schedule using MS Word/Excel.

# 13. Planning Risks and Contingencies

**Limited team size and time.** A maximum of three students must build, test and document the project before a fixed deadline. If development is delayed, testing will be executed in priority order: High-priority cases first, then Medium and Low. High-priority testing will not be skipped to meet the deadline.

**Acceptance-user availability.** Acceptance testing depends on mess/flat students who are not project staff. If too few users are available, the team will use flatmates/classmates as substitute users and record that limitation honestly.

**Incorrect monthly calculation.** A wrong meal rate would damage trust in the whole system. Calculation logic therefore has unit/system tests, including the zero-meal boundary case, and the report shows the formula and totals for manual verification.

**Test-data contamination.** Automated system tests use a temporary database. Selenium tests use demo accounts. Before manual testing, the demo database will be backed up or reset so results can be reproduced.

**Interface changes breaking Selenium tests.** Selenium tests use stable field names and visible text. If wording or layout changes, test scripts will be updated in the same change and the suite re-run.

**Industry reviewer unavailable.** Industry review is optional for extra marks. If no QA Lead/Senior QA can be arranged, the team will skip that part and inform the teacher. No signature, visiting card or meeting proof will be fabricated.

**Copying risk.** The guideline states that copy-paste between groups gives both groups zero. The team will write the report in its own words, use its own screenshots/results and keep Git history/test evidence.

# 14. Approvals

| Role | Name | Signature | Date |
|---|---|---|---|
| Team Member 1 | [Name] |  |  |
| Team Member 2 | [Name] |  |  |
| Team Member 3 / Test Lead | [Name] |  |  |
| QA Lead / Senior QA (optional industry reviewer) | [Only if actually reviewed] |  |  |
