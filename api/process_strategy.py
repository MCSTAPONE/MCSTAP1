# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi import Form
from fastapi.responses import RedirectResponse

from api.shared import templates
from api.database import get_connection

router = APIRouter()


@router.get("/process-strategy")
def process_strategy_list(request: Request):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                ps.id,
                fm.flow_name,
                fm.business_area,
                sm.strategy_id,
                sm.strategy_name
            FROM flow_strategy ps

            JOIN flow_master fm
                ON ps.flow_id = fm.flow_id

            JOIN strategy_master sm
                ON ps.strategy_id = sm.strategy_id

            ORDER BY
                fm.business_area,
                fm.flow_name
        """)

        mappings = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="process_strategy/list.html",
        context={
            "mappings": mappings
        }
    )


@router.get("/process-strategy/create")
def create_mapping_page(request: Request):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                flow_id,
                flow_name,
                business_area
            FROM flow_master
            ORDER BY flow_name
        """)

        flows = cur.fetchall()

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
        name="process_strategy/create.html",
        context={
            "flows": flows,
            "strategies": strategies
        }
    )


@router.post("/process-strategy/create")
def save_mapping(

    flow_id: int = Form(...),
    strategy_id: str = Form(...)

):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            INSERT INTO flow_strategy
            (
                flow_id,
                strategy_id
            )
            VALUES
            (
                %s,%s
            )
        """,
        (
            flow_id,
            strategy_id
        ))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        "/process-strategy",
        status_code=303
    )


@router.get("/process-strategy/delete/{mapping_id}")
def delete_mapping(mapping_id: int):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            DELETE
            FROM flow_strategy
            WHERE id = %s
        """,
        (mapping_id,))

        conn.commit()

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        "/process-strategy",
        status_code=303
    )