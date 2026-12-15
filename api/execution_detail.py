# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import RedirectResponse

from api.database import get_connection
from api.execution_source import execution_source
from api.shared import templates

router = APIRouter()


@router.get("/executions/{execution_id}")
def execution_detail(
    request: Request,
    execution_id: int
):

    conn = get_connection()
    cur = conn.cursor()

    try:
        if execution_source(cur) != "execution_master":
            return RedirectResponse(f"/reports/executions/{execution_id}")


        # ==========================================
        # EXECUTION MASTER
        # ==========================================

        cur.execute(
            """
            SELECT
                execution_id,
                test_case_id,
                start_time,
                end_time,
                duration_seconds,
                execution_status
            FROM execution_master
            WHERE execution_id = %s
            """,
            (execution_id,)
        )

        execution = cur.fetchone()

        # ==========================================
        # EXECUTION DETAILS
        # ==========================================

        cur.execute(
            """
            SELECT
                asset_name,
                sequence_no,
                execution_status,
                result_message
            FROM execution_detail
            WHERE execution_id = %s
            ORDER BY sequence_no
            """,
            (execution_id,)
        )

        details = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="execution_detail.html",
        context={
            "execution": execution,
            "details": details
        }
    )