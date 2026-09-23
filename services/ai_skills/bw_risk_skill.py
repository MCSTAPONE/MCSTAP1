# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection

from services.bw_risk_assessment_service import (BWRiskAssessmentService)


def assess_bw_risk(
        object_name
):

    conn = get_bw_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                id,
                bw_object_name
            FROM bw_dependency_object
            WHERE UPPER(bw_object_name) = UPPER(%s)
        """, (object_name,))

        obj = cur.fetchone()

        if not obj:

            return (
                f"BW Object not found:\n\n"
                f"{object_name}"
            )

        result = (
            BWRiskAssessmentService
            .assess(
                obj["id"]
            )
        )

        answer = (
            "RISK ASSESSMENT\n\n"
        )

        answer += (
            f"Object: "
            f"{obj['bw_object_name']}\n\n"
        )

        answer += (
            f"Risk Score: "
            f"{result['risk_score']}\n"
        )

        answer += (
            f"Risk Level: "
            f"{result['risk_level']}\n\n"
        )

        answer += (
            f"Dependencies: "
            f"{result['dependency_count']}\n"
        )

        answer += (
            f"Processes: "
            f"{result['process_count']}\n\n"
        )

        answer += (
            "Recommendation:\n"
            f"{result['recommendation']}"
        )

        return answer

    finally:

        cur.close()
        conn.close()