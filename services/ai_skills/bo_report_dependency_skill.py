# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


def find_reports_using_object(
        object_name
):

    conn = get_bw_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            WITH RECURSIVE dependency_chain AS (

                SELECT
                    id,
                    bw_object_name

                FROM bw_dependency_object

                WHERE UPPER(bw_object_name) =
                      UPPER(%s)

                UNION ALL

                SELECT
                    t.id,
                    t.bw_object_name

                FROM bw_dependency_relationship r

                JOIN dependency_chain dc
                    ON dc.id =
                       r.source_bw_object_id

                JOIN bw_dependency_object t
                    ON t.id =
                       r.target_bw_object_id
            )

            SELECT DISTINCT
                report_name,
                report_owner,
                business_area,
                criticality

            FROM dependency_chain dc

            JOIN bw_bo_report_mapping m
                ON m.bw_object_id = dc.id

            JOIN bw_bo_report r
                ON r.id = m.report_id

            ORDER BY report_name
        """, (object_name,))

        rows = cur.fetchall()

        if not rows:

            return (
                "No reports found."
            )

        answer = (
            "REPORT DEPENDENCY ANALYSIS\n\n"
        )

        answer += (
            f"BW Object: "
            f"{object_name}\n\n"
        )

        answer += (
            "Reports Found:\n\n"
        )

        for row in rows:

            answer += (
                f"{row['report_name']}\n"
            )

            answer += (
                f"Owner: "
                f"{row['report_owner']}\n"
            )

            answer += (
                f"Area: "
                f"{row['business_area']}\n"
            )

            answer += (
                f"Criticality: "
                f"{row['criticality']}\n\n"
            )

        return answer

    finally:

        cur.close()
        conn.close()