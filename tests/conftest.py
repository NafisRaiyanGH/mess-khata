import io
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlencode

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as mess_app  # noqa: E402


class Response:
    def __init__(self, status, headers, body):
        self.status = status
        self.headers = dict(headers)
        self.body = body.decode(errors="replace")

    @property
    def location(self):
        return unquote(self.headers.get("Location", ""))


class Client:
    """Tiny WSGI test client: no server or browser needed."""

    def __init__(self):
        self.cookie = ""

    def request(self, method, path, data=None):
        if "?" in path:
            path_info, query = path.split("?", 1)
        else:
            path_info, query = path, ""
        body = urlencode(data or {}).encode()
        captured = {}

        def start_response(status, headers):
            captured["status"] = status
            captured["headers"] = headers

        environ = {
            "REQUEST_METHOD": method,
            "PATH_INFO": path_info,
            "QUERY_STRING": query,
            "CONTENT_LENGTH": str(len(body)),
            "CONTENT_TYPE": "application/x-www-form-urlencoded",
            "HTTP_COOKIE": self.cookie,
            "wsgi.input": io.BytesIO(body),
        }
        result = b"".join(mess_app.application(environ, start_response))
        response = Response(captured["status"], captured["headers"], result)
        set_cookie = response.headers.get("Set-Cookie", "")
        if set_cookie.startswith("session="):
            self.cookie = set_cookie.split(";", 1)[0]
            if self.cookie == "session=":
                self.cookie = ""
        return response

    def get(self, path):
        return self.request("GET", path)

    def post(self, path, data=None):
        return self.request("POST", path, data or {})

    def csrf_from(self, path):
        page = self.get(path)
        match = re.search(r'name="csrf" value="([^"]+)"', page.body)
        assert match, f"CSRF token not found on {path}"
        return match.group(1)

    def login(self, email, password):
        return self.post("/login", {"email": email, "password": password})


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(mess_app, "DB_PATH", tmp_path / "test.db")
    mess_app.SESSIONS.clear()
    mess_app.init_db()
    return Client()


@pytest.fixture()
def admin_client(client):
    response = client.login("admin@messkhata.test", "Admin@123")
    assert response.location == "/dashboard"
    return client


@pytest.fixture()
def member_client(client):
    response = client.login("member@messkhata.test", "Member@123")
    assert response.location == "/dashboard"
    return client
