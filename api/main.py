# -*- coding: utf-8 -*-

import os
import win32com.client
from sap.sap_client import SAPClient
from sap.sap_login import SAPLogin

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi import Form
from fastapi.responses import RedirectResponse

from fastapi.responses import JSONResponse
from database.local_postgres import LocalDatabaseOffline
from api.auth import install_auth
from api.database import get_connection
from api.execution_source import execution_source
from api.routes.sap import router as sap_router
from api.routes.pm import router as pm_router
from api.ai_assistant import router as ai_router
from api.shared import templates
from api.repository import router as repository_router
from api.test_cases import router as test_cases_router
from api.flow_library import router as flow_router
from api.script_studio import router as script_router
from api.tdc import router as tdc_router
from api.sdc import (router as sdc_router, page_router as sdc_page_router)
from api.test_execution import router as test_execution_router
from api.reports import router as reports_router
from api import execution_history
from api import execution_detail
from api.test_strategy import router as test_strategy_router
from api.test_plan import router as test_plan_router
from api.coverage_matrix import router as coverage_matrix_router

from services.script_executor import ScriptExecutor
from services.coverage_intelligence import get_coverage_dashboard
from api.process_strategy import router as process_strategy_router
from api.business_area_governance import router as business_area_governance_router
from api.bw_risk_assessment import router as bw_risk_assessment_router
from api.bw_dependency import router as bw_dependency_router
from api.bw_dependency_explorer import router as bw_dependency_explorer_router
from api.bw_impact_analysis import router as bw_impact_analysis_router
from api.bw_business_process import router as bw_business_process_router
from api.bw_process_mapping import router as bw_process_mapping_router
from api.bw_metadata_sync import (router as bw_metadata_sync_router)
from api.bw_infoobjects import (router as bw_infoobjects_router)
from api.bw_queries import (router as bw_queries_router)
from api.bw_relationships import (router as bw_relationships_router)
from api.bw_physical_lineage import (router as bw_physical_lineage_router)
from api.bw_repository_explorer import (router as bw_repository_explorer_router)




app = FastAPI(
    title="SAP Automation Platform"
)

install_auth(app)


@app.exception_handler(LocalDatabaseOffline)
async def local_database_offline(request: Request, exc: LocalDatabaseOffline):
    return JSONResponse(
        {"detail": "Local PostgreSQL is unavailable."},
        status_code=503,
        headers={"Retry-After": "1"},
    )


app.include_router(sap_router)
app.include_router(pm_router)
app.include_router(ai_router)
app.include_router(repository_router)
app.include_router(test_cases_router)
app.include_router(flow_router)
app.include_router(script_router)
app.include_router(tdc_router)
app.include_router(sdc_router)
app.include_router(sdc_page_router)
app.include_router(test_execution_router)
app.include_router(reports_router)
app.include_router(execution_history.router)
app.include_router(execution_detail.router)
app.include_router(test_strategy_router)
app.include_router(test_plan_router)
app.include_router(coverage_matrix_router)
app.include_router(process_strategy_router)
app.include_router(business_area_governance_router)
app.include_router(bw_risk_assessment_router)
app.include_router(bw_dependency_router)
app.include_router(bw_dependency_explorer_router)
app.include_router(bw_impact_analysis_router)
app.include_router(bw_business_process_router)
app.include_router(bw_process_mapping_router)
app.include_router(bw_metadata_sync_router)
app.include_router(bw_infoobjects_router)
app.include_router(bw_queries_router)
app.include_router(bw_relationships_router)
app.include_router(bw_physical_lineage_router)
app.include_router(bw_repository_explorer_router)




app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

app.mount(
    "/js",
    StaticFiles(directory="js"),
    name="js"
)

os.makedirs("allure-report", exist_ok=True)
app.mount(
    "/allure",
    StaticFiles(directory="allure-report"),
    name="allure"
)


@app.get("/api/v1/dashboard")
def dashboard_data():
    conn = get_connection()
    cur = conn.cursor()

    try:

        source = execution_source(cur)
        cur.execute(f"""
            SELECT COUNT(*),
                   COUNT(*) FILTER (WHERE execution_status = 'SUCCESS'),
                   COUNT(*) FILTER (WHERE execution_status = 'FAILED'),
                   COUNT(*) FILTER (WHERE execution_status = 'RUNNING'),
                   COALESCE(ROUND(AVG(duration_seconds)), 0)
            FROM {source}
        """)
        total_executions, success_count, failed_count, running_count, avg_runtime = cur.fetchone()
        cur.execute(f"""
            SELECT execution_id, test_case_id, execution_status, duration_seconds
            FROM {source}
            ORDER BY execution_id DESC
            LIMIT 1
        """)
        latest_execution = cur.fetchone()

    finally:

        cur.close()
        conn.close()

    return {
        "total_executions": total_executions,
        "success_count": success_count,
        "failed_count": failed_count,
        "running_count": running_count,
        "avg_runtime": avg_runtime,
        "latest_execution": latest_execution,
    }


@app.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"title": "MC STAP 1", **dashboard_data()},
    )


@app.get("/")
def home():

    return {
        "status": "running",
        "application": "MC STAP 1"
    }


@app.get("/health")
def health():

    return {
        "framework": "OK"
    }


@app.get("/coverage")
def coverage():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM test_steps
        LIMIT 20
        """
    )

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows
    
@app.get("/pm")
def pm(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="pm.html",
        context={}
    )
    
@app.get("/pm/execution")
def pm_execution(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="pm_execution.html",
        context={}
    )
    
@app.get("/Coverage")
def coverage_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="coverage.html",
        context={}
    )

@app.get("/coverage/summary")
def coverage_summary():

    return get_coverage_dashboard()
    
@app.get("/risk")
def risk_dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="risk.html",
        context={}
    )


    

    
@app.get("/test-scripts")
def test_scripts(request: Request):

    scripts = [
        ["test_iw31.py", "PM", "IW31", "Active"],
        ["test_iw32.py", "PM", "IW32", "Active"],
        ["test_iw33.py", "PM", "IW33", "Active"],
        ["test_iw39.py", "PM", "IW39", "Active"],
        ["test_iw40.py", "PM", "IW40", "Active"],
        ["test_iw41.py", "PM", "IW41", "Active"],
        ["test_iw23.py", "PM", "IW23", "Active"],
        ["test_me51n.py", "PM", "ME51N", "Active"],
        ["test_ko88.py", "PM", "KO88", "Active"]
    ]

    return templates.TemplateResponse(
        request=request,
        name="test_scripts.html",
        context={
            "scripts": scripts
        }
    )
    


    

    
