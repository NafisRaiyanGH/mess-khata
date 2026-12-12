import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/")


@pytest.fixture()
def driver(request):
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(3)
    request.node.driver = browser
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and hasattr(item, "driver"):
        folder = Path(__file__).resolve().parent / "screenshots"
        folder.mkdir(exist_ok=True)
        item.driver.save_screenshot(str(folder / f"{item.name}.png"))


def login(driver, email, password):
    driver.get(f"{BASE_URL}/login")
    email_input = driver.find_element("name", "email")
    password_input = driver.find_element("name", "password")
    submit = driver.find_element("css selector", "[data-testid='login-submit']")
    driver.execute_script(
        "arguments[0].value = arguments[2]; "
        "arguments[1].value = arguments[3]; "
        "arguments[0].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[1].dispatchEvent(new Event('input', {bubbles: true})); "
        "arguments[4].closest('form').requestSubmit(arguments[4]);",
        email_input,
        password_input,
        email,
        password,
        submit,
    )
    WebDriverWait(driver, 15).until(
        lambda d: "/dashboard" in d.current_url
        or "Invalid email or password" in d.page_source
    )
