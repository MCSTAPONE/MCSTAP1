# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi import Form
from fastapi.responses import RedirectResponse

from api.shared import templates
from api.database import get_connection

router = APIRouter()


@router.get("/test-plan")
def test_plan_list(request: Request):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                p.plan_id,
                p.plan_name,
                p.cycle_name,
                p.start_date,
                p.end_date,
                p.status,
                s.strategy_name
            FROM test_plan_master p
            LEFT JOIN strategy_master s
                ON p.strategy_id = s.strategy_id
            ORDER BY p.plan_id
        """)

        plans = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="test_plan/list.html",
        context={
            "plans": plans
        }
    )


@router.get("/test-plan/create")
def create_plan_page(request: Request):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                strategy_id,
                strategy_name
            FROM strategy_master
            ORDER BY strategy_id
        """)

        strategies = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="test_plan/create.html",
        context={
            "strategies": strategies
        }
    )


@router.post("/test-plan/create")
def save_plan(

    plan_id: str = Form(...),
    strategy_id: str = Form(...),
    plan_name: str = Form(...),
    cycle_name: str = Form(...),
    start_date: str = Form(...),
    end_date: str = Form(...),
    status: str = Form(...)

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            INSERT INTO test_plan_master
            (
                plan_id,
                strategy_id,
                plan_name,
                cycle_name,
                start_date,
                end_date,
                status
            )
            VALUES
            (
                %s,%s,%s,%s,%s,%s,%s
            )
        """,
        (
            plan_id,
            strategy_id,
            plan_name,
            cycle_name,
            start_date,
            end_date,
            status
        ))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        "/test-plan",
        status_code=303
    )
    
@router.get("/test-plan/edit/{plan_id}")
def edit_plan(
    request: Request,
    plan_id: str
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                plan_id,
                strategy_id,
                plan_name,
                cycle_name,
                start_date,
                end_date,
                status
            FROM test_plan_master
            WHERE plan_id = %s
        """, (plan_id,))

        plan = cur.fetchone()

        cur.execute("""
            SELECT
                strategy_id,
                strategy_name
            FROM strategy_master
            ORDER BY strategy_id
        """)

        strategies = cur.fetchall()

        cur.execute("""
            SELECT
                id,
                resource_name,
                role_name
            FROM test_plan_resources
            WHERE plan_id = %s
            ORDER BY id
        """, (plan_id,))

        resources = cur.fetchall()

        cur.execute("""
            SELECT
                t.id,
                s.sdc_name,
                s.environment
            FROM test_plan_target t
            JOIN sdc_master s
                ON t.sdc_id = s.sdc_id
            WHERE t.plan_id = %s
            ORDER BY t.id
        """, (plan_id,))

        targets = cur.fetchall()

        cur.execute("""
            SELECT
                p.id,
                c.test_case_id,
                c.title
            FROM test_plan_case p
            JOIN test_cases c
                ON p.test_case_id = c.test_case_id
            WHERE p.plan_id = %s
            ORDER BY c.test_case_id
        """, (plan_id,))

        test_cases = cur.fetchall()

        cur.execute("""
            SELECT
                sdc_id,
                sdc_name
            FROM sdc_master
            WHERE status='Active'
            ORDER BY sdc_name
        """)

        available_sdcs = cur.fetchall()

        cur.execute("""
            SELECT
                test_case_id,
                title
            FROM test_cases
            ORDER BY test_case_id
        """)

        available_test_cases = cur.fetchall()

    finally:

        cur.close()
        conn.close()
        
    resource_count = len(resources)
    target_count = len(targets)
    test_case_count = len(test_cases)

    readiness = "NOT READY"

    if (
        resource_count > 0 and
        target_count > 0 and
        test_case_count > 0
    ):
        readiness = "READY"

    return templates.TemplateResponse(
        request=request,
        name="test_plan/edit.html",
        context={
            "plan": plan,
            "strategies": strategies,
            "resources": resources,
            "targets": targets,
            "test_cases": test_cases,
            "available_sdcs": available_sdcs,
            "available_test_cases": available_test_cases,
            "resource_count": resource_count,
            "target_count": target_count,
            "test_case_count": test_case_count,
            "readiness": readiness
        }
    )
    
@router.post("/test-plan/resource/add")
def add_resource(

    plan_id: str = Form(...),
    resource_name: str = Form(...),
    role_name: str = Form(...)

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            INSERT INTO test_plan_resources
            (
                plan_id,
                resource_name,
                role_name
            )
            VALUES
            (
                %s,%s,%s
            )
        """,
        (
            plan_id,
            resource_name,
            role_name
        ))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-plan/edit/{plan_id}",
        status_code=303
    )
    
@router.get("/test-plan/resource/delete/{resource_id}")
def delete_resource(resource_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT plan_id
            FROM test_plan_resources
            WHERE id=%s
        """, (resource_id,))

        row = cur.fetchone()

        plan_id = row[0]

        cur.execute("""
            DELETE
            FROM test_plan_resources
            WHERE id=%s
        """, (resource_id,))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-plan/edit/{plan_id}",
        status_code=303
    )
    
@router.post("/test-plan/target/add")
def add_target(

    plan_id: str = Form(...),
    sdc_id: int = Form(...)

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            INSERT INTO test_plan_target
            (
                plan_id,
                sdc_id
            )
            VALUES
            (
                %s,%s
            )
        """,
        (
            plan_id,
            sdc_id
        ))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-plan/edit/{plan_id}",
        status_code=303
    )
    
@router.get("/test-plan/target/delete/{target_id}")
def delete_target(target_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT plan_id
            FROM test_plan_target
            WHERE id=%s
        """, (target_id,))

        row = cur.fetchone()

        plan_id = row[0]

        cur.execute("""
            DELETE
            FROM test_plan_target
            WHERE id=%s
        """, (target_id,))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-plan/edit/{plan_id}",
        status_code=303
    )
    
@router.post("/test-plan/test-case/add")
def add_test_case(

    plan_id: str = Form(...),
    test_case_id: str = Form(...)

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            INSERT INTO test_plan_case
            (
                plan_id,
                test_case_id
            )
            VALUES
            (
                %s,%s
            )
        """,
        (
            plan_id,
            test_case_id
        ))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-plan/edit/{plan_id}",
        status_code=303
    )
    
@router.get("/test-plan/test-case/delete/{assignment_id}")
def delete_test_case(assignment_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT plan_id
            FROM test_plan_case
            WHERE id=%s
        """, (assignment_id,))

        row = cur.fetchone()

        plan_id = row[0]

        cur.execute("""
            DELETE
            FROM test_plan_case
            WHERE id=%s
        """, (assignment_id,))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        f"/test-plan/edit/{plan_id}",
        status_code=303
    )
