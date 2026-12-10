"""Capture report screenshots of every Mess-Khata page with Selenium.

1. Start the app in another terminal:  py app.py
2. Run this script:                    py tools/capture_screenshots.py

Screenshots are saved in evidence/app-screenshots/.
"""

import os
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/")
OUT = Path(__file__).resolve().parents[1] / "evidence" / "app-screenshots"
OUT.mkdir(parents=True, exist_ok=True)


def shot(driver, name):
    time.sleep(0.6)
    path = OUT / name
    driver.save_screenshot(str(path))
    print(f"Saved {path}")


def login(driver, email, password):
    driver.get(f"{BASE_URL}/login")
    driver.find_element(By.NAME, "email").send_keys(email)
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "[data-testid='login-submit']").click()
    time.sleep(0.8)


def logout(driver):
    driver.find_element(By.XPATH, "//button[text()='Logout']").click()
    time.sleep(0.6)


def main():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    driver = webdriver.Chrome(options=options)
    try:
        driver.get(f"{BASE_URL}/login")
        shot(driver, "Fig01_Login_Page.png")
        driver.get(f"{BASE_URL}/register")
        shot(driver, "Fig02_Register_Page.png")

        login(driver, "admin@messkhata.test", "Admin@123")
        pages = [
            ("/dashboard", "Fig03_Admin_Dashboard.png"),
            ("/members", "Fig04_Members_Page.png"),
            ("/meals", "Fig05_Meals_Page.png"),
            ("/groceries", "Fig06_Groceries_Page.png"),
            ("/payments", "Fig07_Payments_Page.png"),
            ("/menu", "Fig08_Weekly_Menu_Page.png"),
            ("/requests", "Fig09_Requests_Page.png"),
            ("/report", "Fig10_Monthly_Report_Page.png"),
        ]
        for path, name in pages:
            driver.get(f"{BASE_URL}{path}")
            shot(driver, name)
        logout(driver)

        login(driver, "member@messkhata.test", "Member@123")
        shot(driver, "Fig11_Member_Dashboard.png")
        print("All screenshots captured.")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
