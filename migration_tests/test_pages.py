"""Exercise the production build against local fixtures only, without running SAP."""
import os
from pathlib import Path
import re
import subprocess
import threading
import time

import httpx
import pytest
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from api.shared import templates
from api.auth import install_auth

fixture_api = FastAPI()
install_auth(fixture_api)
password = os.getenv("MCSTAP_ADMIN_PASSWORD") or "admin"
fixture_api.mount("/static", StaticFiles(directory="static"))
fixture_api.mount("/js", StaticFiles(directory="js"))
pages = sorted("/" + re.sub(r"\[[^]]+\]", "7", path.relative_to("frontend/pages").as_posix()[:-4])
               for path in Path("frontend/pages").rglob("*.tsx") if not path.name.startswith("_"))
post_only = {"/bw_metadata_sync/run", "/test-cases/7/execute-result"}


@fixture_api.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def page_fixture(path: str, request: Request):
    if path == "api/v1/dashboard":
        return {"total_executions": 96, "success_count": 84, "failed_count": 9, "running_count": 3,
                "avg_runtime": 52, "latest_execution": [7, "TC007", "SUCCESS", 42]}
    if path == "script-studio/flow-steps/7":
        return [{"sequence_no": 1, "transaction_code": "TEST", "description": "Sample step"}]
    if path == "script-studio/analyze":
        assert (await request.form())["recording_file"].filename == "example.txt"
        return {"success": True, "transaction": "TEST", "action_count": 1, "field_count": 0,
                "fields": [], "actions": [{"seq": 1, "action": "PRESS"}]}
    if path == "script-studio/save":
        form = await request.form()
        assert form["script_name"] == "Example"
        assert "def test_test(sap_session)" in form["generated_script"]
        return RedirectResponse("/script-studio/library", status_code=303)
    if path == "api/sdc":
        return {"items": [{"sdc_id": 4, "sdc_name": "Quality", "environment": "QA",
                           "sap_logon_entry": "Test", "status": "Inactive", "client": "400"}]}
    if path == "coverage/summary":
        return {"modules": [], "total_processes": 1, "total_steps": 2, "automation_maturity": 30}
    if path == "coverage":
        return ["legacy-api"]
    if path == "tdc/new" and request.method == "POST":
        form = await request.form()
        assert form["tdc_name"] == "Example"
        return RedirectResponse("/tdc", status_code=303)
    payload = {
        "objects": [{"id": 7, "bw_object_name": "Order"}],
        "flows": [[7, "Sales flow", "Test flow", "SD", "Active"]],
        "rows": [], "selected_object_id": 7, "script_id": 7,
        "strategy": ["ID", "Test", "Project", "Rel", "SD", "Regression", "Owner", "", "APPROVED"],
        "history": ["Test question"], "answer": "", "steps": [],
        "action_type": "CLICK", "logs": ["OK"], "script_name": "Test script",
    }
    if path == "test-cases":
        payload["rows"] = [[7, "TC7", "Sales order", "SD", "Flow", "Data", "QA", "High"],
                           [8, "TC8", "Purchase", "MM", None, None, None, "Low"]]
    if path == "ai-assistant" and request.method == "POST":
        payload["answer"] = (await request.form())["question"]
    if path == "executions/7":
        payload["execution"] = [7, "TC7", "2026-01-01", None, 1, "SUCCESS"]
    if path == "reports/executions/7":
        payload["execution"] = [7, 1, "TC7", "Test", "SUCCESS", {"order": 42}]
    if path == "test-cases/7/execute-result":
        assert request.method == "POST"
        payload["execution"] = {"execution_id": 107, "status": "SUCCESS", "runtime": {"order": 42}}
    if path == "bw_metadata_sync/run":
        assert request.method == "POST"
        payload["result"] = {"status": "SUCCESS"}
    return templates.TemplateResponse(request=request, name="risk.html", context=payload)


@pytest.fixture(scope="module")
def site():
    server = uvicorn.Server(uvicorn.Config(fixture_api, host="127.0.0.1", port=8000, log_level="error"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    for _ in range(100):
        if server.started:
            break
        time.sleep(.05)
    assert server.started, "Port 8000 must be available for the isolated fixture server"
    process = subprocess.Popen(
        ["node", "node_modules/next/dist/bin/next", "start", "-H", "127.0.0.1", "-p", "18283"],
        cwd="frontend", env=dict(os.environ, FASTAPI_URL="http://127.0.0.1:8000")
    )
    try:
        with httpx.Client(base_url="http://127.0.0.1:18283", timeout=12, trust_env=False) as client:
            for _ in range(100):
                assert process.poll() is None
                try:
                    if client.get("/login").status_code == 200:
                        break
                except httpx.ConnectError:
                    pass
                time.sleep(.1)
            assert client.post("/auth/login", data={"username":"admin","password":password}).status_code == 303
            yield client
    finally:
        process.terminate()
        process.wait(timeout=10)
        server.should_exit = True
        thread.join(timeout=5)


@pytest.mark.parametrize("path", pages)
def test_native_page(site, path):
    response = site.post(path) if path in post_only else site.get(path)
    assert response.status_code == 200
    assert 'id="__NEXT_DATA__"' in response.text
    assert "This page is unavailable" not in response.text


def test_forms_and_json(site):
    assert site.get("/coverage").json() == ["legacy-api"]
    result = site.post("/ai-assistant", data={"question": "Example & test"})
    assert "Example &amp; test" in result.text
    assert "107" in site.post("/test-cases/7/execute-result").text
    saved = site.post("/tdc/new", data={"tdc_name": "Example"})
    assert saved.status_code == 303 and saved.headers["location"] == "/tdc"


def test_browser(site):
    playwright = pytest.importorskip("playwright.sync_api")
    errors = []
    with playwright.sync_playwright() as tool:
        browser = tool.chromium.launch(channel="chrome", headless=True)
        tab = browser.new_page(base_url=str(site.base_url))
        tab.set_default_timeout(6000)
        tab.route("**/*", lambda route: route.continue_() if route.request.url.startswith(str(site.base_url)) else route.abort())
        tab.on("pageerror", lambda error: errors.append((tab.url, str(error)[:150])))
        tab.goto("/dashboard")
        tab.wait_for_url("**/login")
        tab.fill("#username", "admin")
        tab.fill("#password", "wrong")
        tab.click('button[type="submit"]')
        tab.wait_for_selector(".signin [role=alert]")
        tab.fill("#username", "admin")
        tab.fill("#password", password)
        tab.click('button[type="submit"]')
        tab.wait_for_url("**/dashboard")
        tab.wait_for_selector('[data-ready="true"]')
        tab.locator(".distribution button").first.click()
        assert tab.locator(".ring strong").inner_text() == "12"
        tab.get_by_role("button", name="Toggle theme").click()
        tab.keyboard.press("Control+k")
        tab.fill("dialog input", "test strategy")
        tab.press("dialog input", "Enter")
        tab.wait_for_url("**/test-strategy")
        tab.wait_for_selector(".studio.night")
        tab.fill(".table-tools input", "unmatched")
        tab.get_by_text("No matching rows").wait_for()
        tab.get_by_role("button", name="Toggle theme").click()
        tab.get_by_role("button", name="Toggle sidebar").click()
        tab.wait_for_selector(".studio.compact")
        tab.get_by_role("button", name="Toggle sidebar").click()
        for path in pages:
            if path in post_only:
                continue
            tab.goto(path)
            tab.wait_for_function("window.next && window.next.router && window.next.router.isReady")
            if path == "/test-cases":
                tab.fill("#searchInput", "Sales")
                tab.wait_for_function("document.querySelectorAll('#testCaseTable tr').length === 1")
                tab.click('button[title="Delete"]')
                tab.get_by_role("button", name="Cancel").click()
                tab.click('button[title="Execute"]')
                tab.get_by_text("107", exact=False).first.wait_for()
            if path == "/script-studio/builder":
                tab.fill("#script_name", "Example")
                tab.select_option("#flow_id", "7")
                tab.set_input_files('input[type="file"]',
                                    {"name": "example.txt", "mimeType": "text/plain", "buffer": b"example"})
                tab.click("#analyzeBtn")
                tab.click("#createBtn")
                assert "def test_test(sap_session)" in tab.inner_text("#generatedScript")
                tab.click("#saveBtn")
                tab.wait_for_url("**/script-studio/library")
            if path == "/sdc":
                tab.click(".edit-sdc-btn")
                assert tab.input_value("#sdcName") == "Quality"
                tab.click('button[type="reset"]')
                assert tab.input_value("#sdcName") == ""
            if path == "/ai-assistant":
                tab.fill("textarea", "Question from browser")
                tab.press("textarea", "Enter")
                tab.wait_for_selector("pre")
                assert tab.inner_text("pre") == "Question from browser"
            if path == "/test-strategy/edit/7":
                assert tab.input_value("#status") == "APPROVED"
        tab.set_viewport_size({"width": 390, "height": 844})
        for path in ["/dashboard", *pages]:
            if path in post_only:
                continue
            tab.goto(path)
            tab.wait_for_selector('[data-ready="true"]')
            if tab.evaluate("document.documentElement.scrollWidth>window.innerWidth+1"):
                errors.append((path, "Horizontal mobile overflow"))
        tab.get_by_role("button", name="Open navigation").click()
        tab.locator("nav a").first.wait_for()
        tab.keyboard.press("Escape")
        tab.get_by_role("button", name="Sign out").click()
        tab.wait_for_url("**/login")
        tab.goto("/test-cases")
        tab.wait_for_url("**/login")
        browser.close()
    assert not errors, errors



def test_template_route_coverage():
    """Fail when a new FastAPI template handler lacks a corresponding native page."""
    import ast

    native = {
        "/" + p.relative_to("frontend/pages").with_suffix("").as_posix()
        .replace("[", "{").replace("]", "}")
        for p in Path("frontend/pages").rglob("*.tsx")
    }
    native.update(
        "/" + p.parent.relative_to("frontend/app").as_posix()
        for p in Path("frontend/app").rglob("page.tsx")
    )
    required = set()
    for source in Path("api").rglob("*.py"):
        if source.name == "test-cases_not_used.py":
            continue
        tree = ast.parse(source.read_text(encoding="utf-8-sig"))
        for handler in tree.body:
            if not isinstance(handler, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not any(isinstance(node, ast.Attribute) and node.attr == "TemplateResponse"
                       for node in ast.walk(handler)):
                continue
            for decorator in handler.decorator_list:
                if isinstance(decorator, ast.Call) and isinstance(decorator.func, ast.Attribute):
                    if decorator.func.attr in ("get", "post"):
                        required.add(ast.literal_eval(decorator.args[0]))
    assert required and not required - native, required - native
