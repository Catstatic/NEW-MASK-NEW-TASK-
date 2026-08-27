#!/usr/bin/env python3
"""CSIR / GATE Physics Lab — hosted site + built-in cloud locker."""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import time
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path("/home/user")
SITE = ROOT / "site"
LAB_HTML = ROOT / "CSIR_GATE_Tracker_Physics_Lab.html"
DATA = SITE / "data"
DATA.mkdir(parents=True, exist_ok=True)
SECRET_FILE = SITE / "data" / "secret.json"
CLOUD_FILE = SITE / "data" / "cloud_lab.json"
HOST, PORT = "0.0.0.0", 8080

DEFAULT_USER = "arjuna"


def load_secret() -> dict:
    if SECRET_FILE.exists():
        return json.loads(SECRET_FILE.read_text(encoding="utf-8"))
    password = "lab-" + secrets.token_hex(3)
    rec = {
        "user": DEFAULT_USER,
        "password": password,
        "salt": secrets.token_hex(16),
        "created": time.time(),
    }
    rec["phash"] = hashlib.sha256((rec["salt"] + password).encode()).hexdigest()
    SECRET_FILE.write_text(json.dumps(rec, indent=2), encoding="utf-8")
    (SITE / "ACCESS.txt").write_text(
        f"Lab website login\nuser: {rec['user']}\npassword: {password}\n",
        encoding="utf-8",
    )
    return rec


SECRET = load_secret()
SIGN_KEY = hashlib.sha256((SECRET["salt"] + "session").encode()).digest()


def sign_session(exp: int) -> str:
    msg = f"{SECRET['user']}:{exp}".encode()
    sig = hmac.new(SIGN_KEY, msg, hashlib.sha256).hexdigest()
    return f"{exp}.{sig}"


def valid_session(token: str | None) -> bool:
    if not token or "." not in token:
        return False
    exp_s, sig = token.split(".", 1)
    try:
        exp = int(exp_s)
    except ValueError:
        return False
    if exp < time.time():
        return False
    expect = hmac.new(SIGN_KEY, f"{SECRET['user']}:{exp}".encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expect, sig)


LOGIN_PAGE = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Physics Lab — gate</title>
<style>
  html,body{margin:0;min-height:100%;background:#07080a;color:#e8eef4;font:15px/1.45 ui-sans-serif,system-ui;}
  .box{max-width:380px;margin:12vh auto;padding:28px 24px;border:1px solid #2a3340;background:#10141a;border-radius:14px;}
  h1{font-size:1.05rem;letter-spacing:.14em;text-transform:uppercase;margin:0 0 6px;}
  p{opacity:.72;font-size:.86rem;margin:0 0 18px;}
  label{display:block;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;opacity:.6;margin:10px 0 4px;}
  input{width:100%;box-sizing:border-box;padding:10px 12px;border:1px solid #3a4554;background:#07080a;color:#e8eef4;border-radius:8px;}
  button{margin-top:16px;width:100%;padding:12px;border:0;background:#d7e4f0;color:#111;font-weight:700;letter-spacing:.08em;cursor:pointer;border-radius:8px;}
  .err{color:#ff8b8b;min-height:1.2em;font-size:.8rem;margin-top:10px;}
</style></head>
<body>
<div class="box">
  <h1>Physics Lab</h1>
  <p>Private gate. Same locker on phone, PC, and this site.</p>
  <form id="f">
    <label>User</label><input name="user" value="arjuna" autocomplete="username">
    <label>Password</label><input name="password" type="password" autocomplete="current-password" autofocus>
    <button type="submit">ENTER THE LAB</button>
    <div class="err" id="e"></div>
  </form>
</div>
<script>
document.getElementById('f').onsubmit=async function(ev){
  ev.preventDefault();
  var fd=new FormData(ev.target);
  var r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({user:fd.get('user'),password:fd.get('password')}),credentials:'same-origin'});
  var j=await r.json().catch(function(){return {};});
  if(r.ok){ location.href='/'; return; }
  document.getElementById('e').textContent=j.error||'Access denied.';
};
</script>
</body></html>
"""

MANIFEST = {
    "name": "CSIR GATE Physics Lab",
    "short_name": "Physics Lab",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#07080a",
    "theme_color": "#07080a",
    "icons": [],
}


class Handler(BaseHTTPRequestHandler):
    server_version = "PhysicsLab/1.0"

    def log_message(self, fmt, *args):
        print("[lab]", self.address_string(), fmt % args)

    def _cookie_token(self) -> str | None:
        raw = self.headers.get("Cookie", "")
        c = SimpleCookie()
        try:
            c.load(raw)
        except Exception:
            return None
        morsel = c.get("lab_session")
        return morsel.value if morsel else None

    def _authed(self) -> bool:
        return valid_session(self._cookie_token())

    def _send(self, code: int, body: bytes, ctype: str, extra: list[tuple[str, str]] | None = None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "SAMEORIGIN")
        if extra:
            for k, v in extra:
                self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, code: int, obj: dict, extra=None):
        self._send(code, json.dumps(obj).encode(), "application/json; charset=utf-8", extra)

    def _need_auth(self) -> bool:
        if self._authed():
            return False
        path = urlparse(self.path).path
        if path in ("/login", "/api/login", "/manifest.webmanifest", "/health"):
            return False
        if path.startswith("/api/"):
            self._json(401, {"error": "login required"})
            return True
        self.send_response(302)
        self.send_header("Location", "/login")
        self.send_header("Content-Length", "0")
        self.end_headers()
        return True

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health":
            return self._json(200, {"ok": True, "lab": LAB_HTML.exists(), "bytes": LAB_HTML.stat().st_size if LAB_HTML.exists() else 0})
        if path == "/login":
            if self._authed():
                self.send_response(302)
                self.send_header("Location", "/")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            return self._send(200, LOGIN_PAGE.encode(), "text/html; charset=utf-8")
        if path == "/manifest.webmanifest":
            return self._send(200, json.dumps(MANIFEST).encode(), "application/manifest+json")
        if self._need_auth():
            return
        if path == "/api/cloud" or path == "/api/cloud/latest":
            if not CLOUD_FILE.exists():
                return self._json(404, {"error": "no cloud snapshot yet"})
            raw = CLOUD_FILE.read_bytes()
            return self._send(200, raw, "application/json; charset=utf-8")
        if path == "/api/cloud/ping":
            rec = {}
            if CLOUD_FILE.exists():
                try:
                    rec = json.loads(CLOUD_FILE.read_text(encoding="utf-8"))
                except Exception:
                    rec = {}
            return self._json(200, {"ok": True, "hosted": True, "updated": rec.get("updated"), "bytes": CLOUD_FILE.stat().st_size if CLOUD_FILE.exists() else 0})
        if path in ("/", "/index.html", "/lab"):
            if not LAB_HTML.exists():
                return self._send(500, b"lab html missing", "text/plain")
            data = LAB_HTML.read_bytes()
            return self._send(200, data, "text/html; charset=utf-8")
        if path == "/ACCESS.txt":
            return self._send(404, b"no", "text/plain")
        return self._send(404, b"not found", "text/plain")

    def do_POST(self):
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        if path == "/api/login":
            try:
                body = json.loads(raw.decode() or "{}")
            except Exception:
                body = {}
            user = str(body.get("user") or "")
            pw = str(body.get("password") or "")
            ok = user == SECRET["user"] and hmac.compare_digest(
                hashlib.sha256((SECRET["salt"] + pw).encode()).hexdigest(), SECRET["phash"]
            )
            if not ok:
                return self._json(403, {"error": "Wrong user or password."})
            token = sign_session(int(time.time()) + 60 * 60 * 24 * 120)
            extra = [("Set-Cookie", f"lab_session={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=10368000")]
            return self._json(200, {"ok": True}, extra)
        if self._need_auth():
            return
        if path in ("/api/cloud", "/api/cloud/push"):
            try:
                payload = json.loads(raw.decode() or "{}")
            except Exception:
                return self._json(400, {"error": "invalid json"})
            wrap = {"updated": time.time(), "iso": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pack": payload}
            CLOUD_FILE.write_text(json.dumps(wrap), encoding="utf-8")
            return self._json(200, {"ok": True, "updated": wrap["iso"], "bytes": CLOUD_FILE.stat().st_size})
        if path == "/api/logout":
            extra = [("Set-Cookie", "lab_session=; Path=/; Max-Age=0")]
            return self._json(200, {"ok": True}, extra)
        return self._json(404, {"error": "not found"})

    def do_PUT(self):
        self.do_POST()

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", self.headers.get("Origin") or "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,PUT,OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Credentials", "true")
        self.end_headers()


def main():
    if not LAB_HTML.exists():
        raise SystemExit("missing lab html")
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Physics Lab site on http://{HOST}:{PORT}", flush=True)
    print(f"login user={SECRET['user']} password={SECRET['password']}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
