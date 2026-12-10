"""
Mess-Khata Management System
A small full-stack web application for student mess/flat meal accounting.

Stack (intentionally dependency-free so it runs anywhere):
  Frontend : HTML + CSS + a little JavaScript
  Backend  : Python standard library WSGI application
  Database : SQLite

Run:
  py app.py
Then open http://127.0.0.1:5000
"""

from __future__ import annotations

import hashlib
import hmac
import html
import json
import os
import re
import secrets
import threading
import time
import sqlite3
from datetime import date, timedelta
from http.cookies import SimpleCookie
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse
from socketserver import ThreadingMixIn
from wsgiref.simple_server import WSGIServer, make_server


class ThreadingWSGIServer(ThreadingMixIn, WSGIServer):
    """Threaded dev server: Chrome opens several connections at once
    (page, CSS, script, favicon). A single-threaded server can stall a
    form submit or logout behind those, so Selenium waits time out."""
    daemon_threads = True

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("MESS_KHATA_DB", BASE_DIR / "mess_khata.db"))
STATIC_DIR = BASE_DIR / "static"

# In-memory sessions are fine for a local student project/demo.
SESSIONS: dict[str, dict] = {}

_DB_INIT_LOCK = threading.Lock()
_DB_INITIALIZED = False
_DB_INIT_PATH = None


# ---------------------------------------------------------------- database
def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_password(password: str, salt: str | None = None) -> str:
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 120_000)
    return f"{salt}${digest.hex()}"


def check_password(password: str, stored: str) -> bool:
    try:
        salt, _ = stored.split("$", 1)
    except ValueError:
        return False
    return hmac.compare_digest(hash_password(password, salt), stored)


def init_db() -> None:
    """Create tables and seed demo data once per process. The lock stops
    two parallel first requests from seeding the same demo users twice."""
    global _DB_INITIALIZED, _DB_INIT_PATH
    if _DB_INITIALIZED and _DB_INIT_PATH == DB_PATH:
        return
    with _DB_INIT_LOCK:
        if _DB_INITIALIZED and _DB_INIT_PATH == DB_PATH:
            return
        _init_db_once()
        _DB_INIT_PATH = DB_PATH
        _DB_INITIALIZED = True


def _init_db_once() -> None:
    conn = get_db()
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin','member')),
            phone TEXT DEFAULT '',
            active INTEGER NOT NULL DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS meals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            meal_date TEXT NOT NULL,
            breakfast INTEGER NOT NULL DEFAULT 0,
            lunch INTEGER NOT NULL DEFAULT 0,
            dinner INTEGER NOT NULL DEFAULT 0,
            UNIQUE(user_id, meal_date)
        );
        CREATE TABLE IF NOT EXISTS groceries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            buyer_id INTEGER REFERENCES users(id),
            purchase_date TEXT NOT NULL,
            note TEXT DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            amount REAL NOT NULL CHECK(amount > 0),
            payment_date TEXT NOT NULL,
            method TEXT NOT NULL DEFAULT 'Cash'
        );
        CREATE TABLE IF NOT EXISTS menus (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day_name TEXT NOT NULL UNIQUE,
            breakfast TEXT DEFAULT '',
            lunch TEXT DEFAULT '',
            dinner TEXT DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            title TEXT NOT NULL,
            details TEXT DEFAULT '',
            status TEXT NOT NULL DEFAULT 'Pending'
                CHECK(status IN ('Pending','Approved','Rejected')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        seed_demo_data(conn)
    conn.commit()
    conn.close()


def seed_demo_data(conn: sqlite3.Connection) -> None:
    users = [
        ("Mess Admin", "admin@messkhata.test", "Admin@123", "admin", "01710000001"),
        ("Raiyan Member", "member@messkhata.test", "Member@123", "member", "01710000002"),
        ("Talha Chowdhury", "talha@messkhata.test", "Member@123", "member", "01710000003"),
        ("Ayan Rahman", "ayan@messkhata.test", "Member@123", "member", "01710000004"),
    ]
    ids = {}
    for name, email, password, role, phone in users:
        cur = conn.execute(
            "INSERT INTO users(name,email,password_hash,role,phone) VALUES(?,?,?,?,?)",
            (name, email, hash_password(password), role, phone),
        )
        ids[email] = cur.lastrowid

    today = date.today()
    member_ids = [ids["member@messkhata.test"], ids["talha@messkhata.test"], ids["ayan@messkhata.test"]]
    # Sample meals in the current month (only dates that are not in the future).
    for offset in range(0, min(today.day, 10)):
        meal_date = today - timedelta(days=offset)
        if meal_date.month != today.month:
            continue
        for index, user_id in enumerate(member_ids):
            conn.execute(
                "INSERT OR IGNORE INTO meals(user_id,meal_date,breakfast,lunch,dinner) VALUES(?,?,?,?,?)",
                (user_id, meal_date.isoformat(), 1, 1, 0 if (offset + index) % 4 == 0 else 1),
            )
    groceries = [
        ("Rice, oil and spices", 4200, member_ids[0], today.replace(day=1)),
        ("Chicken and vegetables", 2850, member_ids[1], today.replace(day=min(5, today.day))),
        ("Fish, eggs and lentils", 3100, member_ids[2], today.replace(day=min(9, today.day))),
    ]
    for item, amount, buyer, bought in groceries:
        conn.execute(
            "INSERT INTO groceries(item,amount,buyer_id,purchase_date) VALUES(?,?,?,?)",
            (item, amount, buyer, bought.isoformat()),
        )
    for user_id, amount in zip(member_ids, [3000, 2500, 2000]):
        conn.execute(
            "INSERT INTO payments(user_id,amount,payment_date,method) VALUES(?,?,?,?)",
            (user_id, amount, today.replace(day=min(3, today.day)).isoformat(), "bKash"),
        )
    menu = [
        ("Saturday", "Paratha and egg", "Rice, chicken curry", "Rice, dal, vegetables"),
        ("Sunday", "Khichuri", "Rice, fish curry", "Ruti, mixed vegetables"),
        ("Monday", "Bread and banana", "Rice, egg curry", "Rice, lentils, chicken"),
        ("Tuesday", "Paratha and vegetables", "Rice, beef curry", "Khichuri and egg"),
        ("Wednesday", "Noodles", "Rice, fish and dal", "Ruti, chicken curry"),
        ("Thursday", "Khichuri", "Rice, chicken roast", "Rice, vegetables, dal"),
        ("Friday", "Special breakfast", "Polao and chicken", "Light dinner"),
    ]
    conn.executemany("INSERT INTO menus(day_name,breakfast,lunch,dinner) VALUES(?,?,?,?)", menu)
    conn.execute(
        "INSERT INTO requests(user_id,title,details) VALUES(?,?,?)",
        (member_ids[0], "Meal off request", "Please keep my dinner off tomorrow."),
    )


# ------------------------------------------------------------- calculations
def month_bounds(month: str) -> tuple[str, str]:
    """Return [start, end) ISO dates for YYYY-MM, defaulting to this month."""
    if not re.fullmatch(r"\d{4}-\d{2}", month or ""):
        month = date.today().strftime("%Y-%m")
    year, mon = map(int, month.split("-"))
    start = date(year, mon, 1)
    end = date(year + (mon == 12), 1 if mon == 12 else mon + 1, 1)
    return start.isoformat(), end.isoformat()


def monthly_report(conn: sqlite3.Connection, month: str) -> dict:
    start, end = month_bounds(month)
    total_grocery = conn.execute(
        "SELECT COALESCE(SUM(amount),0) FROM groceries WHERE purchase_date>=? AND purchase_date<?",
        (start, end),
    ).fetchone()[0]
    total_meals = conn.execute(
        "SELECT COALESCE(SUM(breakfast+lunch+dinner),0) FROM meals WHERE meal_date>=? AND meal_date<?",
        (start, end),
    ).fetchone()[0]
    meal_rate = (total_grocery / total_meals) if total_meals else 0.0
    rows = []
    members = conn.execute(
        "SELECT * FROM users WHERE role='member' AND active=1 ORDER BY name"
    ).fetchall()
    for member in members:
        meals = conn.execute(
            "SELECT COALESCE(SUM(breakfast+lunch+dinner),0) FROM meals "
            "WHERE user_id=? AND meal_date>=? AND meal_date<?",
            (member["id"], start, end),
        ).fetchone()[0]
        paid = conn.execute(
            "SELECT COALESCE(SUM(amount),0) FROM payments "
            "WHERE user_id=? AND payment_date>=? AND payment_date<?",
            (member["id"], start, end),
        ).fetchone()[0]
        cost = meals * meal_rate
        rows.append(
            {
                "id": member["id"],
                "name": member["name"],
                "email": member["email"],
                "meals": meals,
                "cost": round(cost, 2),
                "paid": round(paid, 2),
                "due": round(cost - paid, 2),
            }
        )
    return {
        "month": month,
        "total_grocery": round(total_grocery, 2),
        "total_meals": total_meals,
        "meal_rate": round(meal_rate, 2),
        "rows": rows,
    }


# ------------------------------------------------------------------ helpers
def esc(value) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def money(value) -> str:
    return f"৳{float(value):,.2f}"


def valid_email(email: str) -> bool:
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email or ""))


def parse_amount(value: str) -> float | None:
    try:
        amount = float(value)
    except (TypeError, ValueError):
        return None
    return amount if amount > 0 else None


def parse_iso_date(value: str) -> date | None:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return None


# --------------------------------------------------------------------- HTML
def layout(title: str, body: str, user=None, csrf: str = "") -> bytes:
    nav = ""
    if user:
        links = [
            ("/dashboard", "Dashboard"),
            ("/members", "Members"),
            ("/meals", "Meals"),
            ("/groceries", "Groceries"),
            ("/payments", "Payments"),
            ("/menu", "Menu"),
            ("/requests", "Requests"),
            ("/report", "Monthly Report"),
        ]
        nav_links = "".join(f'<a data-testid="nav-{href.strip(chr(47))}" href="{href}">{label}</a>' for href, label in links)
        nav = f"""
        <header class="topbar">
          <a class="brand" href="/dashboard">🍚 Mess-Khata</a>
          <nav>{nav_links}</nav>
          <div class="userbox">
            <span>{esc(user['name'])} · {esc(user['role'].title())}</span>
            <form method="post" action="/logout">
              <input type="hidden" name="csrf" value="{esc(csrf)}">
              <button class="btn small ghost" type="submit">Logout</button>
            </form>
          </div>
        </header>"""
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Mess-Khata</title>
<link rel="stylesheet" href="/static/style.css"></head>
<body>{nav}<main class="container">{body}</main>
<footer>Mess-Khata Management System · Student mess meal accounting</footer>
<script src="/static/app.js"></script></body></html>"""
    return page.encode()


def flash(query: dict) -> str:
    out = ""
    if query.get("msg"):
        out += f'<div class="alert success">{esc(query["msg"][0])}</div>'
    if query.get("error"):
        out += f'<div class="alert error">{esc(query["error"][0])}</div>'
    return out


def csrf_field(csrf: str) -> str:
    return f'<input type="hidden" name="csrf" value="{esc(csrf)}">'


def login_page(query, csrf="") -> bytes:
    body = f"""
    <section class="auth-card">
      <h1>🍚 Mess-Khata</h1>
      <p class="muted">Mess meal, bazaar khoroch, payment ar monthly hisab — sob ek jaygay.</p>
      {flash(query)}
      <form method="post" action="/login" class="form">
        <label>Email <input name="email" type="email" required placeholder="admin@messkhata.test"></label>
        <label>Password <input name="password" type="password" required placeholder="Your password"></label>
        <button class="btn primary" type="submit" data-testid="login-submit">Login</button>
      </form>
      <p>New member? <a href="/register">Create an account</a></p>
      <div class="demo">
        <strong>Demo accounts</strong><br>
        Admin: admin@messkhata.test / Admin@123<br>
        Member: member@messkhata.test / Member@123
      </div>
    </section>"""
    return layout("Login", body)


def register_page(query) -> bytes:
    body = f"""
    <section class="auth-card">
      <h1>Create member account</h1>{flash(query)}
      <form method="post" action="/register" class="form">
        <label>Full name <input name="name" required minlength="3"></label>
        <label>Email <input name="email" type="email" required></label>
        <label>Phone <input name="phone" placeholder="017xxxxxxxx"></label>
        <label>Password <input name="password" type="password" required minlength="8"></label>
        <button class="btn primary" type="submit" data-testid="register-submit">Register</button>
      </form>
      <p>Already registered? <a href="/login">Login</a></p>
    </section>"""
    return layout("Register", body)


def table(headers, rows) -> str:
    head = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    if not rows:
        body = f'<tr><td colspan="{len(headers)}" class="muted">No records found.</td></tr>'
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


# ------------------------------------------------------------------- routes
class Request:
    def __init__(self, environ):
        self.method = environ["REQUEST_METHOD"]
        parsed = urlparse(environ.get("PATH_INFO", "/"))
        self.path = parsed.path.rstrip("/") or "/"
        self.query = parse_qs(environ.get("QUERY_STRING", ""))
        length = int(environ.get("CONTENT_LENGTH") or 0)
        raw = environ["wsgi.input"].read(length).decode() if length else ""
        self.form = {k: v[0] for k, v in parse_qs(raw).items()}
        cookie = SimpleCookie(environ.get("HTTP_COOKIE", ""))
        self.session_token = cookie["session"].value if "session" in cookie else ""
        self.session = SESSIONS.get(self.session_token, {})
        if self.session.get("expires", 0) < time.time():
            SESSIONS.pop(self.session_token, None)
            self.session = {}
        self.user = None
        if self.session.get("user_id"):
            conn = get_db()
            self.user = conn.execute(
                "SELECT * FROM users WHERE id=? AND active=1", (self.session["user_id"],)
            ).fetchone()
            conn.close()

    @property
    def csrf(self):
        return self.session.get("csrf", "")

    def csrf_ok(self):
        return bool(self.csrf) and hmac.compare_digest(self.form.get("csrf", ""), self.csrf)


def respond(start_response, body: bytes, status="200 OK", content_type="text/html; charset=utf-8", headers=None):
    all_headers = [("Content-Type", content_type), ("Content-Length", str(len(body)))]
    if headers:
        all_headers.extend(headers)
    start_response(status, all_headers)
    return [body]


def redirect(start_response, location: str, headers=None):
    return respond(start_response, b"", "303 See Other", headers=[("Location", location)] + (headers or []))


def go(path: str, msg: str = "", error: str = "") -> str:
    if msg:
        return f"{path}?msg={quote(msg)}"
    if error:
        return f"{path}?error={quote(error)}"
    return path


def options(items, selected=""):
    out = ""
    for value, label in items:
        mark = " selected" if str(value) == str(selected) else ""
        out += f'<option value="{esc(value)}"{mark}>{esc(label)}</option>'
    return out


def application(environ, start_response):
    init_db()
    req = Request(environ)
    path, method = req.path, req.method

    # Static files
    if path.startswith("/static/"):
        name = Path(path).name
        file_path = STATIC_DIR / name
        if file_path.exists():
            ctype = "text/css" if name.endswith(".css") else "application/javascript"
            return respond(start_response, file_path.read_bytes(), content_type=ctype)
        return respond(start_response, b"Not found", "404 Not Found", "text/plain")

    if path == "/api/health":
        return respond(
            start_response,
            json.dumps({"status": "ok", "app": "Mess-Khata"}).encode(),
            content_type="application/json",
        )

    if path in ("/", "/login"):
        if req.user:
            return redirect(start_response, "/dashboard")
        if method == "POST":
            email = req.form.get("email", "").strip().lower()
            password = req.form.get("password", "")
            conn = get_db()
            user = conn.execute("SELECT * FROM users WHERE email=? AND active=1", (email,)).fetchone()
            conn.close()
            if not user or not check_password(password, user["password_hash"]):
                return redirect(start_response, go("/login", error="Invalid email or password."))
            token = secrets.token_urlsafe(32)
            SESSIONS[token] = {"user_id": user["id"], "csrf": secrets.token_urlsafe(24), "expires": time.time() + 8 * 3600}
            cookie = f"session={token}; Path=/; HttpOnly; SameSite=Lax"
            return redirect(start_response, "/dashboard", headers=[("Set-Cookie", cookie)])
        return respond(start_response, login_page(req.query))

    if path == "/register":
        if req.user:
            return redirect(start_response, "/dashboard")
        if method == "POST":
            name = req.form.get("name", "").strip()
            email = req.form.get("email", "").strip().lower()
            phone = req.form.get("phone", "").strip()
            password = req.form.get("password", "")
            if len(name) < 3 or not valid_email(email) or len(password) < 8:
                return redirect(
                    start_response,
                    go("/register", error="Enter a valid name, email and a password of at least 8 characters."),
                )
            conn = get_db()
            try:
                conn.execute(
                    "INSERT INTO users(name,email,password_hash,role,phone) VALUES(?,?,?,'member',?)",
                    (name, email, hash_password(password), phone),
                )
                conn.commit()
            except sqlite3.IntegrityError:
                conn.close()
                return redirect(start_response, go("/register", error="This email is already registered."))
            conn.close()
            return redirect(start_response, go("/login", msg="Account created. Please login."))
        return respond(start_response, register_page(req.query))

    # Everything below needs login.
    if not req.user:
        if path.startswith("/api/"):
            return respond(start_response, b'{"error":"unauthorized"}', "401 Unauthorized", "application/json")
        return redirect(start_response, go("/login", error="Please login first."))

    user = req.user
    is_admin = user["role"] == "admin"
    conn = get_db()

    if path == "/logout" and method == "POST":
        if req.csrf_ok():
            SESSIONS.pop(req.session_token, None)
        conn.close()
        return redirect(
            start_response,
            go("/login", msg="Logged out successfully."),
            headers=[("Set-Cookie", "session=; Path=/; Max-Age=0; HttpOnly; SameSite=Lax")],
        )

    if method == "POST" and not req.csrf_ok():
        conn.close()
        return respond(start_response, b"Invalid CSRF token", "403 Forbidden", "text/plain")

    if path == "/api/summary":
        data = monthly_report(conn, req.query.get("month", [date.today().strftime("%Y-%m")])[0])
        conn.close()
        return respond(start_response, json.dumps(data).encode(), content_type="application/json")

    if path == "/dashboard":
        month = date.today().strftime("%Y-%m")
        report = monthly_report(conn, month)
        member_count = conn.execute(
            "SELECT COUNT(*) FROM users WHERE role='member' AND active=1"
        ).fetchone()[0]
        pending = conn.execute("SELECT COUNT(*) FROM requests WHERE status='Pending'").fetchone()[0]
        my_row = next((r for r in report["rows"] if r["id"] == user["id"]), None)
        cards = [
            ("Active members", member_count),
            ("Meals this month", report["total_meals"]),
            ("Grocery cost", money(report["total_grocery"])),
            ("Meal rate", money(report["meal_rate"])),
            ("Pending requests", pending),
        ]
        if my_row:
            cards.append(("My due this month", money(my_row["due"])))
        card_html = "".join(
            f'<section class="card stat"><span>{esc(label)}</span><strong>{esc(value)}</strong></section>'
            for label, value in cards
        )
        body = f"""
        <h1>Dashboard</h1>{flash(req.query)}
        <p class="muted">Welcome, {esc(user['name'])}. This month: {esc(month)}</p>
        <div class="grid">{card_html}</div>
        <section class="card"><h2>Quick actions</h2>
          <p><a class="btn primary" href="/meals">Update my meals</a>
          <a class="btn" href="/report">View monthly report</a>
          <a class="btn" href="/requests">Send a request</a></p>
        </section>"""
        conn.close()
        return respond(start_response, layout("Dashboard", body, user, req.csrf))

    if path == "/members":
        if method == "POST":
            if not is_admin:
                conn.close()
                return redirect(start_response, go("/members", error="Only admin can add members."))
            name = req.form.get("name", "").strip()
            email = req.form.get("email", "").strip().lower()
            phone = req.form.get("phone", "").strip()
            password = req.form.get("password", "")
            if len(name) < 3 or not valid_email(email) or len(password) < 8:
                conn.close()
                return redirect(start_response, go("/members", error="Enter valid member details and an 8+ character password."))
            try:
                conn.execute(
                    "INSERT INTO users(name,email,password_hash,role,phone) VALUES(?,?,?,'member',?)",
                    (name, email, hash_password(password), phone),
                )
                conn.commit()
            except sqlite3.IntegrityError:
                conn.close()
                return redirect(start_response, go("/members", error="This email is already registered."))
            conn.close()
            return redirect(start_response, go("/members", msg="Member added successfully."))
        q = req.query.get("q", [""])[0].strip()
        rows = conn.execute(
            "SELECT * FROM users WHERE active=1 AND (name LIKE ? OR email LIKE ?) ORDER BY role DESC, name",
            (f"%{q}%", f"%{q}%"),
        ).fetchall()
        form = ""
        if is_admin:
            form = f"""
            <section class="card"><h2>Add member</h2>
            <form method="post" class="form grid-form">{csrf_field(req.csrf)}
              <label>Name <input name="name" required></label>
              <label>Email <input name="email" type="email" required></label>
              <label>Phone <input name="phone"></label>
              <label>Temporary password <input name="password" type="password" required minlength="8"></label>
              <button class="btn primary" type="submit" data-testid="add-member-submit">Add member</button>
            </form></section>"""
        body = f"""
        <h1>Members</h1>{flash(req.query)}
        <form method="get" class="search"><input name="q" value="{esc(q)}" placeholder="Search name or email">
        <button class="btn" type="submit">Search</button></form>{form}
        {table(['Name','Email','Phone','Role'],
               [[esc(r['name']), esc(r['email']), esc(r['phone']), esc(r['role'].title())] for r in rows])}"""
        conn.close()
        return respond(start_response, layout("Members", body, user, req.csrf))

    if path == "/meals":
        if method == "POST":
            meal_date = parse_iso_date(req.form.get("meal_date", ""))
            if not meal_date:
                conn.close()
                return redirect(start_response, go("/meals", error="Enter a valid meal date."))
            if meal_date < date.today():
                conn.close()
                return redirect(start_response, go("/meals", error="Past meal dates cannot be changed."))
            values = [1 if req.form.get(k) else 0 for k in ("breakfast", "lunch", "dinner")]
            conn.execute(
                """INSERT INTO meals(user_id,meal_date,breakfast,lunch,dinner) VALUES(?,?,?,?,?)
                   ON CONFLICT(user_id,meal_date) DO UPDATE SET
                   breakfast=excluded.breakfast,lunch=excluded.lunch,dinner=excluded.dinner""",
                (user["id"], meal_date.isoformat(), *values),
            )
            conn.commit()
            conn.close()
            return redirect(start_response, go("/meals", msg="Meal preference saved."))
        if is_admin:
            rows = conn.execute(
                """SELECT m.*,u.name FROM meals m JOIN users u ON u.id=m.user_id
                   ORDER BY m.meal_date DESC,u.name LIMIT 100"""
            ).fetchall()
        else:
            rows = conn.execute(
                """SELECT m.*,u.name FROM meals m JOIN users u ON u.id=m.user_id
                   WHERE m.user_id=? ORDER BY m.meal_date DESC LIMIT 100""",
                (user["id"],),
            ).fetchall()
        tomorrow = (date.today() + timedelta(days=1)).isoformat()
        body = f"""
        <h1>Meals</h1>{flash(req.query)}
        <section class="card"><h2>My meal preference</h2>
        <p class="muted">Tick the meals you will take. Leave all unticked for a full meal-off day. Past dates are locked.</p>
        <form method="post" class="form grid-form">{csrf_field(req.csrf)}
          <label>Date <input name="meal_date" type="date" required min="{date.today().isoformat()}" value="{tomorrow}"></label>
          <label class="check"><input type="checkbox" name="breakfast" checked> Breakfast</label>
          <label class="check"><input type="checkbox" name="lunch" checked> Lunch</label>
          <label class="check"><input type="checkbox" name="dinner" checked> Dinner</label>
          <button class="btn primary" type="submit" data-testid="save-meals-submit">Save meals</button>
        </form></section>
        {table(['Date','Member','Breakfast','Lunch','Dinner','Total'],
               [[esc(r['meal_date']),esc(r['name']),r['breakfast'],r['lunch'],r['dinner'],
                 r['breakfast']+r['lunch']+r['dinner']] for r in rows])}"""
        conn.close()
        return respond(start_response, layout("Meals", body, user, req.csrf))

    if path == "/groceries":
        if method == "POST":
            if not is_admin:
                conn.close()
                return redirect(start_response, go("/groceries", error="Only admin can add grocery expenses."))
            item = req.form.get("item", "").strip()
            amount = parse_amount(req.form.get("amount", ""))
            bought = parse_iso_date(req.form.get("purchase_date", ""))
            buyer_id = req.form.get("buyer_id", "")
            if len(item) < 2 or amount is None or not bought or bought > date.today():
                conn.close()
                return redirect(start_response, go("/groceries", error="Enter item, a positive amount and a valid date."))
            conn.execute(
                "INSERT INTO groceries(item,amount,buyer_id,purchase_date,note) VALUES(?,?,?,?,?)",
                (item, amount, int(buyer_id) if buyer_id.isdigit() else user["id"],
                 bought.isoformat(), req.form.get("note", "").strip()),
            )
            conn.commit()
            conn.close()
            return redirect(start_response, go("/groceries", msg="Grocery expense added."))
        q = req.query.get("q", [""])[0].strip()
        rows = conn.execute(
            """SELECT g.*,u.name buyer FROM groceries g LEFT JOIN users u ON u.id=g.buyer_id
               WHERE g.item LIKE ? ORDER BY g.purchase_date DESC,g.id DESC LIMIT 100""",
            (f"%{q}%",),
        ).fetchall()
        members = conn.execute("SELECT id,name FROM users WHERE active=1 ORDER BY name").fetchall()
        form = ""
        if is_admin:
            form = f"""
            <section class="card"><h2>Add grocery expense</h2>
            <form method="post" class="form grid-form">{csrf_field(req.csrf)}
              <label>Item <input name="item" required placeholder="Rice, chicken, vegetables"></label>
              <label>Amount (BDT) <input name="amount" type="number" step="0.01" min="0.01" required></label>
              <label>Buyer <select name="buyer_id">{options([(m['id'],m['name']) for m in members], user['id'])}</select></label>
              <label>Date <input name="purchase_date" type="date" required value="{date.today().isoformat()}"></label>
              <label>Note <input name="note"></label>
              <button class="btn primary" type="submit" data-testid="add-grocery-submit">Add expense</button>
            </form></section>"""
        body = f"""
        <h1>Groceries / Bazaar</h1>{flash(req.query)}
        <form method="get" class="search"><input name="q" value="{esc(q)}" placeholder="Search grocery item">
        <button class="btn" type="submit">Search</button></form>{form}
        {table(['Date','Item','Buyer','Amount','Note'],
               [[esc(r['purchase_date']),esc(r['item']),esc(r['buyer'] or '-'),money(r['amount']),esc(r['note'])] for r in rows])}"""
        conn.close()
        return respond(start_response, layout("Groceries", body, user, req.csrf))

    if path == "/payments":
        if method == "POST":
            if not is_admin:
                conn.close()
                return redirect(start_response, go("/payments", error="Only admin can record payments."))
            amount = parse_amount(req.form.get("amount", ""))
            paid_on = parse_iso_date(req.form.get("payment_date", ""))
            member_id = req.form.get("user_id", "")
            method_name = req.form.get("method", "Cash").strip() or "Cash"
            if amount is None or not paid_on or paid_on > date.today() or not member_id.isdigit():
                conn.close()
                return redirect(start_response, go("/payments", error="Select a member and enter a positive amount and valid date."))
            conn.execute(
                "INSERT INTO payments(user_id,amount,payment_date,method) VALUES(?,?,?,?)",
                (int(member_id), amount, paid_on.isoformat(), method_name),
            )
            conn.commit()
            conn.close()
            return redirect(start_response, go("/payments", msg="Payment recorded."))
        if is_admin:
            rows = conn.execute(
                """SELECT p.*,u.name FROM payments p JOIN users u ON u.id=p.user_id
                   ORDER BY p.payment_date DESC,p.id DESC LIMIT 100"""
            ).fetchall()
        else:
            rows = conn.execute(
                """SELECT p.*,u.name FROM payments p JOIN users u ON u.id=p.user_id
                   WHERE p.user_id=? ORDER BY p.payment_date DESC,p.id DESC LIMIT 100""",
                (user["id"],),
            ).fetchall()
        members = conn.execute(
            "SELECT id,name FROM users WHERE role='member' AND active=1 ORDER BY name"
        ).fetchall()
        form = ""
        if is_admin:
            form = f"""
            <section class="card"><h2>Record payment</h2>
            <form method="post" class="form grid-form">{csrf_field(req.csrf)}
              <label>Member <select name="user_id">{options([(m['id'],m['name']) for m in members])}</select></label>
              <label>Amount (BDT) <input name="amount" type="number" step="0.01" min="0.01" required></label>
              <label>Date <input name="payment_date" type="date" required value="{date.today().isoformat()}"></label>
              <label>Method <select name="method">{options([('Cash','Cash'),('bKash','bKash'),('Nagad','Nagad'),('Bank','Bank')])}</select></label>
              <button class="btn primary" type="submit" data-testid="record-payment-submit">Record payment</button>
            </form></section>"""
        body = f"""
        <h1>Payments</h1>{flash(req.query)}{form}
        {table(['Date','Member','Method','Amount'],
               [[esc(r['payment_date']),esc(r['name']),esc(r['method']),money(r['amount'])] for r in rows])}"""
        conn.close()
        return respond(start_response, layout("Payments", body, user, req.csrf))

    if path == "/menu":
        if method == "POST":
            if not is_admin:
                conn.close()
                return redirect(start_response, go("/menu", error="Only admin can update the menu."))
            day = req.form.get("day_name", "").strip()
            if day not in {"Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"}:
                conn.close()
                return redirect(start_response, go("/menu", error="Select a valid day."))
            conn.execute(
                """INSERT INTO menus(day_name,breakfast,lunch,dinner) VALUES(?,?,?,?)
                   ON CONFLICT(day_name) DO UPDATE SET breakfast=excluded.breakfast,
                   lunch=excluded.lunch,dinner=excluded.dinner""",
                (day, req.form.get("breakfast", "").strip(),
                 req.form.get("lunch", "").strip(), req.form.get("dinner", "").strip()),
            )
            conn.commit()
            conn.close()
            return redirect(start_response, go("/menu", msg="Menu updated."))
        order = {"Saturday": 1, "Sunday": 2, "Monday": 3, "Tuesday": 4,
                 "Wednesday": 5, "Thursday": 6, "Friday": 7}
        rows = sorted(conn.execute("SELECT * FROM menus").fetchall(),
                      key=lambda r: order.get(r["day_name"], 99))
        form = ""
        if is_admin:
            days = [(d, d) for d in order]
            form = f"""
            <section class="card"><h2>Update menu</h2>
            <form method="post" class="form grid-form">{csrf_field(req.csrf)}
              <label>Day <select name="day_name">{options(days)}</select></label>
              <label>Breakfast <input name="breakfast" required></label>
              <label>Lunch <input name="lunch" required></label>
              <label>Dinner <input name="dinner" required></label>
              <button class="btn primary" type="submit" data-testid="save-menu-submit">Save menu</button>
            </form></section>"""
        body = f"""
        <h1>Weekly Menu</h1>{flash(req.query)}{form}
        {table(['Day','Breakfast','Lunch','Dinner'],
               [[esc(r['day_name']),esc(r['breakfast']),esc(r['lunch']),esc(r['dinner'])] for r in rows])}"""
        conn.close()
        return respond(start_response, layout("Menu", body, user, req.csrf))

    if path == "/requests":
        if method == "POST":
            action = req.form.get("action", "create")
            if action == "status":
                if not is_admin:
                    conn.close()
                    return redirect(start_response, go("/requests", error="Only admin can change request status."))
                status = req.form.get("status", "")
                request_id = req.form.get("request_id", "")
                if status not in {"Pending", "Approved", "Rejected"} or not request_id.isdigit():
                    conn.close()
                    return redirect(start_response, go("/requests", error="Invalid request status."))
                conn.execute("UPDATE requests SET status=? WHERE id=?", (status, int(request_id)))
                conn.commit()
                conn.close()
                return redirect(start_response, go("/requests", msg="Request status updated."))
            title = req.form.get("title", "").strip()
            details = req.form.get("details", "").strip()
            if len(title) < 3:
                conn.close()
                return redirect(start_response, go("/requests", error="Enter a request title."))
            conn.execute(
                "INSERT INTO requests(user_id,title,details) VALUES(?,?,?)",
                (user["id"], title, details),
            )
            conn.commit()
            conn.close()
            return redirect(start_response, go("/requests", msg="Request submitted."))
        if is_admin:
            rows = conn.execute(
                """SELECT r.*,u.name FROM requests r JOIN users u ON u.id=r.user_id
                   ORDER BY r.id DESC LIMIT 100"""
            ).fetchall()
        else:
            rows = conn.execute(
                """SELECT r.*,u.name FROM requests r JOIN users u ON u.id=r.user_id
                   WHERE r.user_id=? ORDER BY r.id DESC LIMIT 100""",
                (user["id"],),
            ).fetchall()
        rendered = []
        for r in rows:
            action = esc(r["status"])
            if is_admin:
                action = f"""
                <form method="post" class="inline-form">{csrf_field(req.csrf)}
                  <input type="hidden" name="action" value="status">
                  <input type="hidden" name="request_id" value="{r['id']}">
                  <select name="status">{options([(s,s) for s in ('Pending','Approved','Rejected')], r['status'])}</select>
                  <button class="btn small" type="submit">Update</button>
                </form>"""
            rendered.append([r["id"], esc(r["name"]), esc(r["title"]), esc(r["details"]), action])
        body = f"""
        <h1>Requests</h1>{flash(req.query)}
        <section class="card"><h2>New request</h2>
        <form method="post" class="form">{csrf_field(req.csrf)}
          <input type="hidden" name="action" value="create">
          <label>Title <input name="title" required placeholder="Meal off / grocery request / complaint"></label>
          <label>Details <textarea name="details" rows="3"></textarea></label>
          <button class="btn primary" type="submit" data-testid="submit-request-submit">Submit request</button>
        </form></section>
        {table(['ID','Member','Title','Details','Status'], rendered)}"""
        conn.close()
        return respond(start_response, layout("Requests", body, user, req.csrf))

    if path == "/report":
        month = req.query.get("month", [date.today().strftime("%Y-%m")])[0]
        report = monthly_report(conn, month)
        rows = [
            [esc(r["name"]), r["meals"], money(r["cost"]), money(r["paid"]), money(r["due"])]
            for r in report["rows"]
        ]
        body = f"""
        <h1>Monthly Report</h1>{flash(req.query)}
        <form method="get" class="search">
          <input name="month" type="month" value="{esc(report['month'])}">
          <button class="btn primary" type="submit" data-testid="show-report-submit">Show report</button>
        </form>
        <div class="grid">
          <section class="card stat"><span>Total grocery</span><strong>{money(report['total_grocery'])}</strong></section>
          <section class="card stat"><span>Total meals</span><strong>{report['total_meals']}</strong></section>
          <section class="card stat"><span>Meal rate</span><strong>{money(report['meal_rate'])}</strong></section>
        </div>
        <p class="muted">Formula: Meal rate = Total grocery cost ÷ Total meals. Member cost = Member meals × Meal rate. Due = Cost − Paid.</p>
        {table(['Member','Meals','Cost','Paid','Due'], rows)}"""
        conn.close()
        return respond(start_response, layout("Monthly Report", body, user, req.csrf))

    conn.close()
    body = "<h1>404</h1><p>Page not found.</p><p><a href='/dashboard'>Go to dashboard</a></p>"
    return respond(start_response, layout("Not Found", body, user, req.csrf), "404 Not Found")


if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", "5000"))
    print(f"Mess-Khata running at http://127.0.0.1:{port}")
    print("Demo admin: admin@messkhata.test / Admin@123")
    print("Demo member: member@messkhata.test / Member@123")
    host = os.environ.get("HOST", "127.0.0.1")
    with make_server(host, port, application, server_class=ThreadingWSGIServer) as server:
        server.serve_forever()
