# MC STAP local migration

From the repository root on Windows with Python 3.11, Node 24 and npm, use the following for a fresh install. The existing venv points to a different Windows account.

```powershell
py -3.11 -m venv .venv-fastapi
.\.venv-fastapi\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-fastapi\Scripts\python.exe -m pip install playwright
npm.cmd --prefix frontend ci
npm.cmd --prefix frontend run build
.\.venv-fastapi\Scripts\python.exe -m pytest --noconftest -q migration_tests
.\start-local.ps1
```

Open http://127.0.0.1:3000/login. The local username and initial password are both `admin`. Set `MCSTAP_ADMIN_PASSWORD` in the launcher environment to change the password before startup. Sessions expire after eight hours, sign-out or backend restart. Keep this single-worker configuration on loopback. Stop the launcher with Ctrl+C. Rebuild after frontend changes. Tests need ports 8000, 18282 and 18283 free. The optional browser test uses installed Google Chrome and the Playwright Python package. Use the default backend URL for tests. Next.js resolves rewrite destinations at build time, so set FASTAPI_URL consistently at build and runtime if launching the servers manually.

## Routing

The login screen and six original Next.js screens live in frontend/app. The remaining 60 pages live in frontend/pages. These include two POST-only result screens and the Script Studio recorder connection check. All 66 FastAPI paths that render templates have native Next.js counterparts. The recorder screen uses the existing SAP session check. It does not implement recording of GUI actions.

Dynamic Pages Router screens use frontend/lib/pageData.ts to request JSON with the Accept header application/vnd.mcstap.page+json. FastAPI returns page values before Jinja rendering. Form submissions use the same path, form fields and redirect targets as the original handlers. Unmatched paths, including static assets and API operations, pass through to FastAPI. Keep the case of /Coverage for the dashboard and /coverage for the JSON endpoint.

The backend still serves existing Jinja templates on port 8000 for comparison. Script Studio transaction and logout information and BW risk assessment had no source templates, so use port 3000 for those pages. Business area governance and BW risk assessment now have registered routers. Sign-in and sign-out use POST /auth/login and /auth/logout. The health endpoint remains publicly accessible.

## Data and verification

Set MCSTAP_DATABASE_URL in the process environment for api.database connections or use the existing local sap_automation settings. Other database modules may use independent settings. No database is created or restored by the launcher. The history queries prefer execution_master and otherwise use test_execution_runs. In the latter case details redirect to the matching execution report.

Before cutover, compare both interfaces against a test database, including empty history, status counts, runtime data, detail links, downloads and form submissions. Verify SAP transactions in an authorized test system. The automated tests use SQLite for the original history schema and mocks for reporting and schema fallback. Page tests run a separate fixture API with sample data. The browser test visits GET screens and exercises selected forms, filtering, script generation, and SDC edit and reset. They do not run SAP transactions. Existing hardcoded credentials and access controls require review before deployment outside localhost.
