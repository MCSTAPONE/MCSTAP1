"""Single-user authentication for the local, single-worker launcher."""
import os
import secrets
import time

from fastapi import FastAPI, Form, Request
from fastapi.responses import JSONResponse, RedirectResponse

COOKIE = "mcstap_session"
LIFETIME = 8 * 60 * 60


def install_auth(app: FastAPI):
    sessions: dict[str, float] = {}
    password = (os.getenv("MCSTAP_ADMIN_PASSWORD") or "admin").encode()

    @app.middleware("http")
    async def require_session(request: Request, call_next):
        path = request.url.path
        if path not in {"/health", "/auth/login", "/auth/logout", "/login"}:
            token = request.cookies.get(COOKIE, "")
            if sessions.get(token, 0) <= time.monotonic():
                sessions.pop(token, None)
                if request.method == "GET" and "text/html" in request.headers.get("accept", ""):
                    return RedirectResponse("/login", status_code=303)
                return JSONResponse({"detail": "Sign in required"}, status_code=401)
        response = await call_next(request)
        response.headers["Cache-Control"] = "private, no-store"
        return response

    @app.get("/login", include_in_schema=False)
    async def login_page(request: Request):
        from api.shared import templates
        error = "Incorrect username or password." if request.query_params.get("error") else None
        return templates.TemplateResponse(request=request, name="login.html", context={"error": error})

    @app.post("/auth/login", include_in_schema=False)
    async def sign_in(request: Request, username: str = Form(""), password_input: str = Form("", alias="password")):
        if username != "admin" or not secrets.compare_digest(password_input.encode(), password):
            return RedirectResponse("/login?error=1", status_code=303)
        now = time.monotonic()
        for key, expiry in list(sessions.items()):
            if expiry <= now:
                del sessions[key]
        sessions.pop(request.cookies.get(COOKIE, ""), None)
        token = secrets.token_urlsafe(32)
        sessions[token] = now + LIFETIME
        response = RedirectResponse("/dashboard", status_code=303)
        response.set_cookie(COOKIE, token, max_age=LIFETIME, httponly=True,
                            samesite="lax", secure=request.url.scheme == "https")
        return response

    @app.get("/auth/session", include_in_schema=False)
    async def session():
        return {"username": "admin"}

    @app.post("/auth/logout", include_in_schema=False)
    async def sign_out(request: Request):
        sessions.pop(request.cookies.get(COOKIE, ""), None)
        response = RedirectResponse("/login", status_code=303)
        response.delete_cookie(COOKIE)
        return response
