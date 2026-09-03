# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi import Form
from fastapi.responses import RedirectResponse
from api.shared import templates
from api.database import get_connection

router = APIRouter()


@router.get("/test-strategy")
def test_strategy_list(request: Request):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                strategy_id,
                strategy_name,
                project_name,
                release_name,
                sap_module,
                strategy_type,
                owner,
                status
            FROM strategy_master
            ORDER BY strategy_id
        """)

        rows = cur.fetchall()

    finally:
        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="test_strategy/list.html",
        context={
            "strategies": rows
        }
    )


@router.get("/test-strategy/create")
def create_strategy_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="test_strategy/create.html",
        context={}
    )


@router.post("/test-strategy/create")
def save_strategy(

    strategy_id: str = Form(...),
    strategy_name: str = Form(...),
    project_name: str = Form(""),
    release_name: str = Form(""),
    sap_module: str = Form(""),
    strategy_type: str = Form(""),
    owner: str = Form(""),
    review_date: str = Form(""),
    status: str = Form("DRAFT")

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            INSERT INTO strategy_master
            (
                strategy_id,
                strategy_name,
                project_name,
                release_name,
                sap_module,
                strategy_type,
                owner,
                review_date,
                status
            )
            VALUES
            (
                %s,%s,%s,%s,%s,%s,%s,%s,%s
            )
        """,
        (
            strategy_id,
            strategy_name,
            project_name,
            release_name,
            sap_module,
            strategy_type,
            owner,
            review_date,
            status
        ))

        conn.commit()

    finally:
        cur.close()
        conn.close()

    return RedirectResponse(
        "/test-strategy",
        status_code=303
    )


@router.get("/test-strategy/edit/{strategy_id}")
def edit_strategy(
    request: Request,
    strategy_id: str
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                strategy_id,
                strategy_name,
                project_name,
                release_name,
                sap_module,
                strategy_type,
                owner,
                review_date,
                status
            FROM strategy_master
            WHERE strategy_id = %s
        """, (strategy_id,))

        row = cur.fetchone()

        cur.execute("""
            SELECT
                id,
                objective_name,
                description
            FROM strategy_objective
            WHERE strategy_id = %s
            ORDER BY id
        """, (strategy_id,))

        objectives = cur.fetchall()
        
        cur.execute("""
            SELECT
                id,
                scope_type,
                process_name
            FROM strategy_scope
            WHERE strategy_id = %s
            ORDER BY id
        """, (strategy_id,))

        scopes = cur.fetchall()
        
        cur.execute("""
            SELECT
                id,
                business_process,
                impact_score,
                probability_score,
                risk_score,
                risk_level
            FROM strategy_risk
            WHERE strategy_id = %s
            ORDER BY id
        """, (strategy_id,))

        risks = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="test_strategy/edit.html",
        context={
            "strategy": row,
            "objectives": objectives,
            "scopes": scopes,
            "risks": risks
            
        }
    )


@router.post("/test-strategy/update/{strategy_id}")
def update_strategy(

    strategy_id: str,

    strategy_name: str = Form(...),
    project_name: str = Form(""),
    release_name: str = Form(""),
    sap_module: str = Form(""),
    strategy_type: str = Form(""),
    owner: str = Form(""),
    review_date: str = Form(""),
    status: str = Form("DRAFT")

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            UPDATE strategy_master
            SET
                strategy_name = %s,
                project_name = %s,
                release_name = %s,
                sap_module = %s,
                strategy_type = %s,
                owner = %s,
                review_date = %s,
                status = %s
            WHERE strategy_id = %s
        """,
        (
            strategy_name,
            project_name,
            release_name,
            sap_module,
            strategy_type,
            owner,
            review_date,
            status,
            strategy_id
        ))

        conn.commit()

    finally:
        cur.close()
        conn.close()

    return RedirectResponse(
        "/test-strategy",
        status_code=303
    )
    
@router.post("/test-strategy/objective/add")
def add_objective(

    strategy_id: str = Form(...),
    objective_name: str = Form(...),
    description: str = Form("")

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            INSERT INTO strategy_objective
            (
                strategy_id,
                objective_name,
                description
            )
            VALUES
            (
                %s,%s,%s
            )
            """,
            (
                strategy_id,
                objective_name,
                description
            )
        )

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-strategy/edit/{strategy_id}",
        status_code=303
    )
    
@router.post("/test-strategy/scope/add")
def add_scope(

    strategy_id: str = Form(...),
    scope_type: str = Form(...),
    process_name: str = Form(...)

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            INSERT INTO strategy_scope
            (
                strategy_id,
                scope_type,
                process_name
            )
            VALUES
            (
                %s,%s,%s
            )
            """,
            (
                strategy_id,
                scope_type,
                process_name
            )
        )

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-strategy/edit/{strategy_id}",
        status_code=303
    )
    
@router.get("/test-strategy/scope/delete/{scope_id}")
def delete_scope(scope_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            SELECT strategy_id
            FROM strategy_scope
            WHERE id = %s
            """,
            (scope_id,)
        )

        row = cur.fetchone()

        if not row:

            return RedirectResponse(
                "/test-strategy",
                status_code=303
            )

        strategy_id = row[0]

        cur.execute(
            """
            DELETE
            FROM strategy_scope
            WHERE id = %s
            """,
            (scope_id,)
        )

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-strategy/edit/{strategy_id}",
        status_code=303
    )
    
@router.post("/test-strategy/risk/add")
def add_risk(

    strategy_id: str = Form(...),
    business_process: str = Form(...),
    impact_score: int = Form(...),
    probability_score: int = Form(...)

):

    risk_score = impact_score * probability_score

    if risk_score >= 15:
        risk_level = "HIGH"
    elif risk_score >= 6:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            INSERT INTO strategy_risk
            (
                strategy_id,
                business_process,
                impact_score,
                probability_score,
                risk_score,
                risk_level
            )
            VALUES
            (
                %s,%s,%s,%s,%s,%s
            )
            """,
            (
                strategy_id,
                business_process,
                impact_score,
                probability_score,
                risk_score,
                risk_level
            )
        )

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-strategy/edit/{strategy_id}",
        status_code=303
    )
    
@router.get("/test-strategy/risk/delete/{risk_id}")
def delete_risk(risk_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            SELECT strategy_id
            FROM strategy_risk
            WHERE id=%s
            """,
            (risk_id,)
        )

        row = cur.fetchone()

        if not row:

            return RedirectResponse(
                "/test-strategy",
                status_code=303
            )

        strategy_id = row[0]

        cur.execute(
            """
            DELETE
            FROM strategy_risk
            WHERE id=%s
            """,
            (risk_id,)
        )

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-strategy/edit/{strategy_id}",
        status_code=303
    )
    
@router.get("/test-strategy/objective/delete/{objective_id}")
def delete_objective(objective_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            SELECT strategy_id
            FROM strategy_objective
            WHERE id = %s
            """,
            (objective_id,)
        )

        row = cur.fetchone()

        if not row:
            return RedirectResponse(
                "/test-strategy",
                status_code=303
            )

        strategy_id = row[0]

        cur.execute(
            """
            DELETE
            FROM strategy_objective
            WHERE id=%s
            """,
            (objective_id,)
        )

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-strategy/edit/{strategy_id}",
        status_code=303
    )


@router.get("/test-strategy/delete/{strategy_id}")
def delete_strategy(strategy_id: str):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            DELETE FROM strategy_master
            WHERE strategy_id = %s
        """, (strategy_id,))

        conn.commit()

    finally:
        cur.close()
        conn.close()

    return RedirectResponse(
        "/test-strategy",
        status_code=303
    )
