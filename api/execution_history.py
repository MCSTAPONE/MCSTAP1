# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.database import get_connection
from api.execution_source import execution_source
from api.shared import templates

router = APIRouter()


@router.get("/api/v1/executions")
def history_rows():
    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            f"""
            SELECT
                execution_id,
                test_case_id,
                start_time,
                end_time,
                duration_seconds,
                execution_status
            FROM {execution_source(cur)}
            ORDER BY execution_id DESC
            """
        )

        rows = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return rows


@router.get("/executions")
def execution_history(request: Request):
    rows = history_rows()
    return templates.TemplateResponse(
        request=request,
        name="execution_history.html",
        context={
            "rows": rows
        }
    )