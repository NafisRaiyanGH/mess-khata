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
    driver.find_element("name", "email").send_keys(email)
    driver.find_element("name", "password").send_keys(password)
    driver.execute_script(
        "arguments[0].click();",
        driver.find_element("css selector", "[data-testid='login-submit']"),
    )
    WebDriverWait(driver, 15).until(
        lambda d: "/dashboard" in d.current_url
        or "Invalid email or password" in d.page_source
    )
