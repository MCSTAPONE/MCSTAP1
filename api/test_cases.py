# -*- coding: utf-8 -*-

from typing import Optional

from fastapi import APIRouter
from fastapi import Form
from fastapi import Request
from fastapi.responses import RedirectResponse

from api.database import get_connection
from api.shared import templates


router = APIRouter()


@router.get("/test-cases")
def test_cases(
    request: Request
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        # ==========================================
        # TEST CASE LIST
        # ==========================================

        cur.execute(
            """
            SELECT
                tc.id,
                tc.test_case_id,
                tc.title,
                tc.module,
                fm.flow_name,
                tm.tdc_name,
                sm.sdc_name,
                tc.priority
            FROM test_cases tc
            LEFT JOIN flow_master fm
                ON tc.flow_id = fm.flow_id
            LEFT JOIN tdc_master tm
                ON tc.tdc_id = tm.tdc_id
            LEFT JOIN sdc_master sm
                ON tc.sdc_id = sm.sdc_id
            ORDER BY tc.id
            """
        )

        rows = cur.fetchall()

        # ==========================================
        # AVAILABLE FLOWS
        # ==========================================

        cur.execute(
            """
            SELECT
                flow_id,
                flow_name
            FROM flow_master
            ORDER BY flow_name
            """
        )

        flows = cur.fetchall()

        # ==========================================
        # ACTIVE TDC RECORDS
        # ==========================================

        cur.execute(
            """
            SELECT
                tdc_id,
                tdc_name
            FROM tdc_master
            WHERE status = 'Active'
            ORDER BY tdc_name
            """
        )

        tdcs = cur.fetchall()

        # ==========================================
        # ACTIVE SDC RECORDS
        # ==========================================

        cur.execute(
            """
            SELECT
                sdc_id,
                sdc_name,
                environment,
                client
            FROM sdc_master
            WHERE status = 'Active'
            ORDER BY sdc_name
            """
        )

        sdcs = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="test_cases.html",
        context={
            "rows": rows,
            "flows": flows,
            "tdcs": tdcs,
            "sdcs": sdcs
        }
    )


@router.post("/test-cases/save")
def save_test_case(
    title: str = Form(...),
    module: str = Form(...),
    flow_id: int = Form(...),
    tdc_id: int = Form(...),
    sdc_id: int = Form(...),
    priority: str = Form(...)
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        # ==========================================
        # VALIDATE FLOW
        # ==========================================

        cur.execute(
            """
            SELECT
                flow_id
            FROM flow_master
            WHERE flow_id = %s
            """,
            (
                flow_id,
            )
        )

        flow = cur.fetchone()

        if not flow:

            raise ValueError(
                "The selected Flow does not exist."
            )

        # ==========================================
        # VALIDATE ACTIVE TDC
        # ==========================================

        cur.execute(
            """
            SELECT
                tdc_id
            FROM tdc_master
            WHERE tdc_id = %s
            AND status = 'Active'
            """,
            (
                tdc_id,
            )
        )

        active_tdc = cur.fetchone()

        if not active_tdc:

            raise ValueError(
                "The selected Test Data Container "
                "does not exist or is inactive."
            )

        # ==========================================
        # VALIDATE ACTIVE SDC
        # ==========================================

        cur.execute(
            """
            SELECT
                sdc_id
            FROM sdc_master
            WHERE sdc_id = %s
            AND status = 'Active'
            """,
            (
                sdc_id,
            )
        )

        active_sdc = cur.fetchone()

        if not active_sdc:

            raise ValueError(
                "The selected System Data Container "
                "does not exist or is inactive."
            )

        # ==========================================
        # GENERATE NEXT TEST CASE ID
        # ==========================================

        cur.execute(
            """
            SELECT
                COALESCE(
                    MAX(
                        CAST(
                            SUBSTRING(
                                test_case_id
                                FROM 3
                            )
                            AS INTEGER
                        )
                    ),
                    0
                )
            FROM test_cases
            WHERE test_case_id ~ '^TC[0-9]+$'
            """
        )

        last_test_case_number = (
            cur.fetchone()[0]
        )

        next_test_case_number = (
            last_test_case_number + 1
        )

        test_case_id = (
            f"TC{next_test_case_number:04d}"
        )

        # ==========================================
        # SAVE TEST CASE
        # ==========================================

        cur.execute(
            """
            INSERT INTO test_cases
            (
                test_case_id,
                title,
                module,
                flow_id,
                tdc_id,
                sdc_id,
                priority
            )
            VALUES
            (
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s
            )
            """,
            (
                test_case_id,
                title.strip(),
                module.strip().upper(),
                flow_id,
                tdc_id,
                sdc_id,
                priority.strip()
            )
        )

        conn.commit()

    except Exception:

        conn.rollback()
        raise

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        url="/test-cases",
        status_code=303
    )


@router.get("/test-cases/edit/{test_case_id}")
def edit_test_case(
    request: Request,
    test_case_id: str
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        # ==========================================
        # TEST CASE
        # ==========================================

        cur.execute(
            """
            SELECT
                tc.test_case_id,
                tc.title,
                tc.module,
                tc.flow_id,
                fm.flow_name,
                tc.tdc_id,
                tm.tdc_name,
                tc.sdc_id,
                sm.sdc_name,
                tc.priority
            FROM test_cases tc

            LEFT JOIN flow_master fm
                ON tc.flow_id = fm.flow_id

            LEFT JOIN tdc_master tm
                ON tc.tdc_id = tm.tdc_id

            LEFT JOIN sdc_master sm
                ON tc.sdc_id = sm.sdc_id

            WHERE tc.test_case_id = %s
               OR tc.id::text = %s
            """,
            (
                test_case_id,
                test_case_id
            )
        )

        row = cur.fetchone()

        # ==========================================
        # FLOWS
        # ==========================================

        cur.execute(
            """
            SELECT
                flow_id,
                flow_name
            FROM flow_master
            ORDER BY flow_name
            """
        )

        flows = cur.fetchall()

        # ==========================================
        # ACTIVE TDCS
        # ==========================================

        cur.execute(
            """
            SELECT
                tdc_id,
                tdc_name
            FROM tdc_master
            WHERE status = 'Active'
            ORDER BY tdc_name
            """
        )

        tdcs = cur.fetchall()

        # ==========================================
        # ACTIVE SDCS
        # ==========================================

        cur.execute(
            """
            SELECT
                sdc_id,
                sdc_name
            FROM sdc_master
            WHERE status = 'Active'
            ORDER BY sdc_name
            """
        )

        sdcs = cur.fetchall()

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_test_case.html",
        context={
            "row": row,
            "flows": flows,
            "tdcs": tdcs,
            "sdcs": sdcs
        }
    )

@router.post("/test-cases/edit/{test_case_id}")
def update_test_case(
    test_case_id: str,
    title: Optional[str] = Form(None),
    module: Optional[str] = Form(None),
    flow_id: Optional[int] = Form(None),
    tdc_id: Optional[int] = Form(None),
    sdc_id: Optional[int] = Form(None),
    priority: Optional[str] = Form(None)
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        clean_title = (
            title.strip()
            if title and title.strip()
            else None
        )

        clean_module = (
            module.strip()
            if module and module.strip()
            else None
        )

        clean_priority = (
            priority.strip()
            if priority and priority.strip()
            else None
        )

        cur.execute(
            """
            UPDATE test_cases
            SET
                title = COALESCE(
                    %s,
                    title
                ),

                module = COALESCE(
                    %s,
                    module
                ),

                flow_id = COALESCE(
                    %s,
                    flow_id
                ),

                tdc_id = COALESCE(
                    %s,
                    tdc_id
                ),

                sdc_id = COALESCE(
                    %s,
                    sdc_id
                ),

                priority = COALESCE(
                    %s,
                    priority
                )

            WHERE test_case_id = %s
               OR id::text = %s
            """,
            (
                clean_title,
                clean_module,
                flow_id,
                tdc_id,
                sdc_id,
                clean_priority,
                test_case_id,
                test_case_id
            )
        )

        conn.commit()

    except Exception:

        conn.rollback()
        raise

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        url="/test-cases",
        status_code=303
    )


@router.get("/test-cases/view/{test_case_id}")
def view_test_case(
    request: Request,
    test_case_id: str
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            SELECT
		    tc.test_case_id,
		    tc.title,
		    tc.module,
		    fm.flow_name,
		    tm.tdc_name,
		    sm.sdc_name,
		    sm.environment,
		    sm.client,
		    sm.language,
		    tc.priority
		FROM test_cases tc

		LEFT JOIN flow_master fm
		    ON tc.flow_id = fm.flow_id

		LEFT JOIN tdc_master tm
		    ON tc.tdc_id = tm.tdc_id

		LEFT JOIN sdc_master sm
		    ON tc.sdc_id = sm.sdc_id

            WHERE tc.test_case_id = %s
               OR tc.id::text = %s
            """,
            (
                test_case_id,
                test_case_id
            )
        )

        row = cur.fetchone()

        row_list = (
            list(row)
            if row
            else []
        )

    finally:

        cur.close()
        conn.close()

    return templates.TemplateResponse(
        request=request,
        name="view_test_case.html",
        context={
            "row": row_list
        }
    )


@router.get("/test-cases/delete/{test_case_id}")
def delete_test_case(
    test_case_id: str
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            DELETE FROM test_cases
            WHERE test_case_id = %s
               OR id::text = %s
            """,
            (
                test_case_id,
                test_case_id
            )
        )

        conn.commit()

    except Exception:

        conn.rollback()
        raise

    finally:

        cur.close()
        conn.close()

    return RedirectResponse(
        url="/test-cases",
        status_code=303
    )