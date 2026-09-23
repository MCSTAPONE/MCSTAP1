# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection

from services.bw_impact_analysis_service import (
    BWImpactAnalysisService
)


def analyze_bw_impact(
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
            BWImpactAnalysisService
            .analyze(
                obj["id"]
            )
        )

        answer = (
            "BW IMPACT ANALYSIS\n\n"
        )

        answer += (
            f"Object: "
            f"{obj['bw_object_name']}\n\n"
        )

        answer += (
            f"Affected Objects: "
            f"{result['impact_count']}\n"
        )

        answer += (
            f"Dependency Depth: "
            f"{result['dependency_depth']}\n\n"
        )

        answer += (
            "Affected Processes:\n"
        )

        for process in result[
            "affected_processes"
        ]:

            answer += (
                f"- {process}\n"
            )

        answer += "\nAffected Owners:\n"

        for owner in result[
            "affected_owners"
        ]:

            answer += (
                f"- {owner}\n"
            )

        answer += (
            "\nAffected Areas:\n"
        )

        for area in result[
            "affected_areas"
        ]:

            answer += (
                f"- {area}\n"
            )

        answer += (
            f"\nBusiness Impact: "
            f"{result['business_impact']}"
        )

        return answer

    finally:

        cur.close()
        conn.close()