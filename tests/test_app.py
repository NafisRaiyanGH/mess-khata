"""Automated system tests mapped to docs/TEST_CASES.md (TC01-TC30)."""

import json
from datetime import date, timedelta

import app as mess_app


def test_TC01_health_api(client):
    response = client.get("/api/health")
    assert response.status.startswith("200")
    assert json.loads(response.body)["status"] == "ok"


def test_TC02_login_page_loads(client):
    response = client.get("/login")
    assert "Mess-Khata" in response.body
    assert 'name="password"' in response.body


def test_TC03_valid_admin_login(client):
    response = client.login("admin@messkhata.test", "Admin@123")
    assert response.location == "/dashboard"


def test_TC04_valid_member_login(client):
    response = client.login("member@messkhata.test", "Member@123")
    assert response.location == "/dashboard"


def test_TC05_wrong_password_rejected(client):
    response = client.login("admin@messkhata.test", "Wrong@123")
    assert "Invalid email or password" in response.location


def test_TC06_sql_injection_does_not_bypass_login(client):
    response = client.login("' OR '1'='1", "' OR '1'='1")
    assert response.location != "/dashboard"


def test_TC07_protected_page_redirects_to_login(client):
    response = client.get("/dashboard")
    assert response.location.startswith("/login")


def test_TC08_register_new_member(client):
    response = client.post(
        "/register",
        {"name": "New Student", "email": "new@messkhata.test",
         "phone": "01712345678", "password": "Student@123"},
    )
    assert "Account created" in response.location
    assert client.login("new@messkhata.test", "Student@123").location == "/dashboard"


def test_TC09_duplicate_email_rejected(client):
    response = client.post(
        "/register",
        {"name": "Duplicate User", "email": "member@messkhata.test",
         "phone": "", "password": "Student@123"},
    )
    assert "already registered" in response.location


def test_TC10_short_password_rejected(client):
    response = client.post(
        "/register",
        {"name": "Short Pass", "email": "short@messkhata.test",
         "phone": "", "password": "123"},
    )
    assert "at least 8" in response.location


def test_TC11_dashboard_shows_monthly_summary(admin_client):
    response = admin_client.get("/dashboard")
    assert "Meals this month" in response.body
    assert "Meal rate" in response.body


def test_TC12_member_search(member_client):
    response = member_client.get("/members?q=Talha")
    assert "Talha Chowdhury" in response.body
    assert "Ayan Rahman" not in response.body


def test_TC13_admin_can_add_member(admin_client):
    csrf = admin_client.csrf_from("/members")
    response = admin_client.post(
        "/members",
        {"csrf": csrf, "name": "Added Member", "email": "added@messkhata.test",
         "phone": "01799999999", "password": "Added@123"},
    )
    assert "Member added" in response.location


def test_TC14_member_cannot_add_member(member_client):
    csrf = member_client.csrf_from("/dashboard")
    response = member_client.post(
        "/members",
        {"csrf": csrf, "name": "Blocked Member", "email": "blocked@messkhata.test",
         "phone": "", "password": "Blocked@123"},
    )
    assert "Only admin" in response.location


def test_TC15_member_can_save_future_meals(member_client):
    csrf = member_client.csrf_from("/meals")
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    response = member_client.post(
        "/meals",
        {"csrf": csrf, "meal_date": tomorrow, "breakfast": "on", "lunch": "on"},
    )
    assert "Meal preference saved" in response.location


def test_TC16_past_meal_date_rejected(member_client):
    csrf = member_client.csrf_from("/meals")
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    response = member_client.post(
        "/meals", {"csrf": csrf, "meal_date": yesterday, "lunch": "on"}
    )
    assert "Past meal dates" in response.location


def test_TC17_admin_can_add_grocery(admin_client):
    csrf = admin_client.csrf_from("/groceries")
    response = admin_client.post(
        "/groceries",
        {"csrf": csrf, "item": "Test rice", "amount": "1500",
         "buyer_id": "2", "purchase_date": date.today().isoformat(), "note": "Weekly"},
    )
    assert "Grocery expense added" in response.location


def test_TC18_negative_grocery_amount_rejected(admin_client):
    csrf = admin_client.csrf_from("/groceries")
    response = admin_client.post(
        "/groceries",
        {"csrf": csrf, "item": "Bad item", "amount": "-500",
         "buyer_id": "2", "purchase_date": date.today().isoformat()},
    )
    assert "positive amount" in response.location


def test_TC19_member_cannot_add_grocery(member_client):
    csrf = member_client.csrf_from("/dashboard")
    response = member_client.post(
        "/groceries",
        {"csrf": csrf, "item": "Blocked", "amount": "100",
         "purchase_date": date.today().isoformat()},
    )
    assert "Only admin" in response.location


def test_TC20_admin_can_record_payment(admin_client):
    csrf = admin_client.csrf_from("/payments")
    response = admin_client.post(
        "/payments",
        {"csrf": csrf, "user_id": "2", "amount": "1000",
         "payment_date": date.today().isoformat(), "method": "bKash"},
    )
    assert "Payment recorded" in response.location


def test_TC21_zero_payment_rejected(admin_client):
    csrf = admin_client.csrf_from("/payments")
    response = admin_client.post(
        "/payments",
        {"csrf": csrf, "user_id": "2", "amount": "0",
         "payment_date": date.today().isoformat(), "method": "Cash"},
    )
    assert "positive amount" in response.location


def test_TC22_admin_can_update_menu(admin_client):
    csrf = admin_client.csrf_from("/menu")
    response = admin_client.post(
        "/menu",
        {"csrf": csrf, "day_name": "Friday", "breakfast": "Paratha",
         "lunch": "Polao", "dinner": "Soup"},
    )
    assert "Menu updated" in response.location
    assert "Polao" in admin_client.get("/menu").body


def test_TC23_member_can_submit_request(member_client):
    csrf = member_client.csrf_from("/requests")
    response = member_client.post(
        "/requests",
        {"csrf": csrf, "action": "create", "title": "Extra grocery request",
         "details": "Please buy eggs."},
    )
    assert "Request submitted" in response.location


def test_TC24_admin_can_approve_request(admin_client):
    csrf = admin_client.csrf_from("/requests")
    response = admin_client.post(
        "/requests",
        {"csrf": csrf, "action": "status", "request_id": "1", "status": "Approved"},
    )
    assert "Request status updated" in response.location


def test_TC25_monthly_report_calculation(admin_client):
    response = admin_client.get("/report")
    assert "Meal rate" in response.body
    assert "Formula:" in response.body


def test_TC26_summary_api_requires_login(client):
    assert client.get("/api/summary").status.startswith("401")


def test_TC27_summary_api_returns_report(admin_client):
    response = admin_client.get("/api/summary")
    data = json.loads(response.body)
    assert data["total_meals"] > 0
    assert data["meal_rate"] > 0
    assert len(data["rows"]) >= 3


def test_TC28_logout_blocks_dashboard(admin_client):
    csrf = admin_client.csrf_from("/dashboard")
    admin_client.post("/logout", {"csrf": csrf})
    assert admin_client.get("/dashboard").location.startswith("/login")


def test_TC29_xss_text_is_escaped(member_client):
    csrf = member_client.csrf_from("/requests")
    member_client.post(
        "/requests",
        {"csrf": csrf, "action": "create",
         "title": "<script>alert(1)</script>", "details": "xss check"},
    )
    body = member_client.get("/requests").body
    assert "<script>alert(1)</script>" not in body
    assert "&lt;script&gt;" in body


def test_TC30_unknown_page_returns_404(admin_client):
    assert admin_client.get("/no-such-page").status.startswith("404")


def test_meal_rate_zero_meals_is_safe(client):
    conn = mess_app.get_db()
    report = mess_app.monthly_report(conn, "2099-01")
    conn.close()
    assert report["total_meals"] == 0
    assert report["meal_rate"] == 0
