"""Selenium browser tests for Mess-Khata, in TC01-TC30 order.

Start the app first in another terminal:
    py app.py
Then run:
    python -m pytest selenium_tests -v
Set HEADLESS=0 to watch Chrome.
"""

import time
from datetime import date, timedelta

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from conftest import BASE_URL, login


def wait_url(driver, text):
    # 15 seconds: the dev server can be slow to answer while Chrome also
    # fetches the page, CSS and script in parallel, and the full 30-test
    # suite runs Chrome fresh for every test on a modest laptop.
    WebDriverWait(driver, 15).until(EC.url_contains(text))


def wait_text(driver, text):
    WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "body"), text)
    )


def by_testid(driver, testid):
    return driver.find_element(By.CSS_SELECTOR, f"[data-testid='{testid}']")


def js_click(driver, element):
    """Click an element with JavaScript instead of Selenium's mouse click.
    A plain Selenium click sometimes lands but does nothing in headed
    Chrome (proven by the Logout button in TC24: the click left the
    browser on the page, while a JavaScript action worked instantly).
    A JavaScript click still runs the browser's own form validation,
    unlike form.submit(), so validation tests such as TC10 still work."""
    driver.execute_script("arguments[0].click();", element)


def unique_email(prefix):
    return f"{prefix}{int(time.time() * 1000)}@selenium.test"


def logout(driver):
    """Log out by submitting the logout form with JavaScript. A plain
    Selenium click on the Logout button does nothing in headed Chrome
    on the Requests page (proven by debug_tc24b.py on 2026-12-11: the
    click left the browser on /requests still logged in, while the JS
    submit reached /login instantly), so the click is not used at all.
    The POST — including the CSRF token — is identical, so the server
    cannot tell the difference."""
    driver.execute_script(
        "document.querySelector(\"form[action='/logout']\").submit()"
    )
    wait_url(driver, "/login")


def test_TC01_health_api_returns_ok(driver):
    driver.get(f"{BASE_URL}/api/health")
    assert "Mess-Khata" in driver.page_source
    assert '"ok"' in driver.page_source


def test_TC02_login_page_loads(driver):
    driver.get(f"{BASE_URL}/login")
    assert "Mess-Khata" in driver.page_source
    assert driver.find_element(By.NAME, "email").is_displayed()
    assert driver.find_element(By.NAME, "password").is_displayed()
    assert by_testid(driver, "login-submit").is_displayed()
    assert "Create an account" in driver.page_source


def test_TC03_admin_login(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    wait_url(driver, "/dashboard")
    assert "Meal rate" in driver.page_source


def test_TC04_member_login(driver):
    login(driver, "member@messkhata.test", "Member@123")
    wait_url(driver, "/dashboard")
    assert "My due this month" in driver.page_source


def test_TC05_wrong_password_stays_on_login(driver):
    login(driver, "admin@messkhata.test", "Wrong@123")
    wait_text(driver, "Invalid email or password")
    assert "/login" in driver.current_url
    assert "Invalid email or password" in driver.page_source


def test_TC06_sql_injection_does_not_bypass_login(driver):
    driver.get(f"{BASE_URL}/login")
    email_input = driver.find_element(By.NAME, "email")
    password_input = driver.find_element(By.NAME, "password")
    submit = by_testid(driver, "login-submit")
    # The email field is type="email", so Chrome would block the injection
    # string before it ever reaches the server. Disable browser validation,
    # set the payload explicitly, and submit through requestSubmit() so the
    # server itself must reject the injection attempt. Waiting for the
    # rejection redirect avoids polling the page during navigation, which
    # previously caused a WebDriver "unhandled inspector error".
    driver.execute_script(
        "const form = arguments[0].closest('form'); "
        "form.noValidate = true; "
        "arguments[0].value = arguments[2]; "
        "arguments[1].value = arguments[3]; "
        "form.requestSubmit(arguments[4]);",
        email_input,
        password_input,
        "' OR '1'='1",
        "' OR '1'='1",
        submit,
    )
    wait_url(driver, "/login?error=")
    assert "Invalid email or password" in driver.page_source
    assert "/dashboard" not in driver.current_url
    assert "/login" in driver.current_url


def test_TC07_protected_page_redirects(driver):
    driver.get(f"{BASE_URL}/dashboard")
    assert "/login" in driver.current_url


def test_TC08_register_new_member(driver):
    email = unique_email("student")
    driver.get(f"{BASE_URL}/register")
    driver.find_element(By.NAME, "name").send_keys("Selenium Student")
    driver.find_element(By.NAME, "email").send_keys(email)
    driver.find_element(By.NAME, "phone").send_keys("01712345678")
    driver.find_element(By.NAME, "password").send_keys("Student@123")
    js_click(driver, by_testid(driver, "register-submit"))
    wait_url(driver, "/login")
    login(driver, email, "Student@123")
    wait_url(driver, "/dashboard")


def test_TC09_duplicate_email_rejected(driver):
    driver.get(f"{BASE_URL}/register")
    driver.find_element(By.NAME, "name").send_keys("Duplicate Student")
    driver.find_element(By.NAME, "email").send_keys("member@messkhata.test")
    driver.find_element(By.NAME, "password").send_keys("Student@123")
    js_click(driver, by_testid(driver, "register-submit"))
    WebDriverWait(driver, 15).until(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "body"), "This email is already registered."
        )
    )
    assert "This email is already registered." in driver.page_source


def test_TC10_short_password_blocked(driver):
    driver.get(f"{BASE_URL}/register")
    driver.find_element(By.NAME, "name").send_keys("Short Password")
    driver.find_element(By.NAME, "email").send_keys(unique_email("short"))
    password = driver.find_element(By.NAME, "password")
    password.send_keys("123")
    js_click(driver, by_testid(driver, "register-submit"))
    assert "/register" in driver.current_url
    assert password.get_attribute("validationMessage")


def test_TC11_dashboard_shows_summary(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    wait_url(driver, "/dashboard")
    for label in ["Active members", "Meals this month", "Grocery cost", "Meal rate"]:
        assert label in driver.page_source


def test_TC12_member_search(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/members?q=Talha")
    assert "Talha Chowdhury" in driver.page_source
    assert "Ayan Rahman" not in driver.page_source


def test_TC13_admin_adds_member(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/members")
    driver.find_element(By.NAME, "name").send_keys("Selenium Member")
    driver.find_element(By.NAME, "email").send_keys(unique_email("member"))
    driver.find_element(By.NAME, "phone").send_keys("01799999999")
    driver.find_element(By.NAME, "password").send_keys("Member@123")
    js_click(driver, by_testid(driver, "add-member-submit"))
    wait_text(driver, "Member added successfully")
    assert "Member added successfully" in driver.page_source


def test_TC14_member_cannot_add_member(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/members")
    assert not driver.find_elements(By.CSS_SELECTOR, "[data-testid='add-member-submit']")


def test_TC15_member_saves_future_meals(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/meals")
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    date_input = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.NAME, "meal_date"))
    )
    driver.execute_script(
        "arguments[0].value = arguments[1]; "
        "arguments[0].dispatchEvent(new Event('change', {bubbles: true}));",
        date_input,
        tomorrow,
    )
    for meal in ("breakfast", "lunch"):
        box = driver.find_element(By.NAME, meal)
        if not box.is_selected():
            js_click(driver, box)
    dinner = driver.find_element(By.NAME, "dinner")
    if dinner.is_selected():
        js_click(driver, dinner)
    driver.execute_script(
        "arguments[0].closest('form').requestSubmit();",
        by_testid(driver, "save-meals-submit"),
    )
    wait_text(driver, "Meal preference saved")
    assert "Meal preference saved" in driver.page_source


def test_TC16_past_meal_date_rejected(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/meals")
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    date_input = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.NAME, "meal_date"))
    )
    driver.execute_script(
        "arguments[0].removeAttribute('min'); arguments[0].value = arguments[1];",
        date_input, yesterday,
    )
    js_click(driver, by_testid(driver, "save-meals-submit"))
    wait_text(driver, "Past meal dates cannot be changed")
    assert "Past meal dates cannot be changed" in driver.page_source


def test_TC17_admin_adds_grocery(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/groceries")
    item = f"Selenium rice {int(time.time())}"
    driver.find_element(By.NAME, "item").send_keys(item)
    driver.find_element(By.NAME, "amount").send_keys("1500")
    js_click(driver, by_testid(driver, "add-grocery-submit"))
    wait_text(driver, "Grocery expense added")
    assert "Grocery expense added" in driver.page_source
    assert item in driver.page_source


def test_TC18_negative_grocery_rejected(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/groceries")
    driver.find_element(By.NAME, "item").send_keys("Negative item")
    amount = driver.find_element(By.NAME, "amount")
    driver.execute_script(
        "arguments[0].removeAttribute('min'); arguments[0].value = '-500';", amount
    )
    js_click(driver, by_testid(driver, "add-grocery-submit"))
    wait_text(driver, "positive amount")
    assert "positive amount" in driver.page_source


def test_TC19_member_cannot_add_grocery(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/groceries")
    assert not driver.find_elements(By.CSS_SELECTOR, "[data-testid='add-grocery-submit']")


def test_TC20_admin_records_payment(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/payments")
    driver.find_element(By.NAME, "amount").send_keys("1000")
    Select(driver.find_element(By.NAME, "method")).select_by_visible_text("bKash")
    js_click(driver, by_testid(driver, "record-payment-submit"))
    wait_text(driver, "Payment recorded")
    assert "Payment recorded" in driver.page_source


def test_TC21_zero_payment_rejected(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/payments")
    amount = driver.find_element(By.NAME, "amount")
    driver.execute_script(
        "arguments[0].removeAttribute('min'); arguments[0].value = '0';", amount
    )
    js_click(driver, by_testid(driver, "record-payment-submit"))
    wait_text(driver, "positive amount")
    assert "positive amount" in driver.page_source


def test_TC22_admin_updates_menu(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/menu")
    Select(driver.find_element(By.NAME, "day_name")).select_by_visible_text("Friday")
    driver.find_element(By.NAME, "breakfast").send_keys("Paratha")
    driver.find_element(By.NAME, "lunch").send_keys("Polao")
    driver.find_element(By.NAME, "dinner").send_keys("Soup")
    js_click(driver, by_testid(driver, "save-menu-submit"))
    wait_text(driver, "Menu updated")
    assert "Menu updated" in driver.page_source


def test_TC23_member_submits_request(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/requests")
    title = f"Selenium request {int(time.time())}"
    title_input = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.NAME, "title"))
    )
    details_input = driver.find_element(By.NAME, "details")
    driver.execute_script(
        "arguments[0].value = arguments[2]; "
        "arguments[1].value = arguments[3]; "
        "arguments[0].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[1].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[4].closest('form').requestSubmit();",
        title_input,
        details_input,
        title,
        "Please buy eggs.",
        by_testid(driver, "submit-request-submit"),
    )
    wait_text(driver, "Request submitted")
    assert "Request submitted" in driver.page_source
    assert title in driver.page_source


def test_TC24_admin_approves_request(driver):
    title = f"Approve me {int(time.time() * 1000)}"
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/requests")
    title_input = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.NAME, "title"))
    )
    details_input = driver.find_element(By.NAME, "details")
    driver.execute_script(
        "arguments[0].value = arguments[2]; "
        "arguments[1].value = arguments[3]; "
        "arguments[0].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[1].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[4].closest('form').requestSubmit();",
        title_input,
        details_input,
        title,
        "Please approve.",
        by_testid(driver, "submit-request-submit"),
    )
    wait_text(driver, "Request submitted")
    logout(driver)
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/requests")
    row = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located(
            (By.XPATH, f"//tr[contains(., '{title}')]")
        )
    )
    Select(row.find_element(By.NAME, "status")).select_by_visible_text("Approved")
    update_button = row.find_element(By.XPATH, ".//button[text()='Update']")
    driver.execute_script(
        "arguments[0].closest('form').requestSubmit(arguments[0]);",
        update_button,
    )
    wait_text(driver, "Request status updated")
    assert "Request status updated" in driver.page_source
    row = driver.find_element(By.XPATH, f"//tr[contains(., '{title}')]")
    assert "Approved" in row.text


def test_TC25_report_page_opens(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    nav_report = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='nav-report']"))
    )
    js_click(driver, nav_report)
    wait_url(driver, "/report")
    assert "Monthly Report" in driver.page_source
    assert "Meal rate" in driver.page_source


def test_TC26_summary_api_requires_login(driver):
    driver.get(f"{BASE_URL}/api/summary")
    assert "unauthorized" in driver.page_source.lower()


def test_TC27_summary_api_returns_report(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/api/summary")
    assert "meal_rate" in driver.page_source
    assert "total_grocery" in driver.page_source


def test_TC28_logout_blocks_dashboard(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    logout(driver)
    driver.get(f"{BASE_URL}/dashboard")
    assert "/login" in driver.current_url


def test_TC29_xss_text_is_escaped(driver):
    login(driver, "member@messkhata.test", "Member@123")
    driver.get(f"{BASE_URL}/requests")
    title_input = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.NAME, "title"))
    )
    details_input = driver.find_element(By.NAME, "details")
    driver.execute_script(
        "arguments[0].value = arguments[2]; "
        "arguments[1].value = arguments[3]; "
        "arguments[0].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[1].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[4].closest('form').requestSubmit();",
        title_input,
        details_input,
        "<script>alert(1)</script>",
        "xss check",
        by_testid(driver, "submit-request-submit"),
    )
    wait_text(driver, "xss check")
    assert "<script>alert(1)</script>" not in driver.page_source
    assert "&lt;script&gt;" in driver.page_source


def test_TC30_unknown_page_returns_404(driver):
    login(driver, "admin@messkhata.test", "Admin@123")
    driver.get(f"{BASE_URL}/no-such-page")
    assert "404" in driver.page_source
    assert "Page not found" in driver.page_source
