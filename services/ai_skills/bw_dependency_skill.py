# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection

from services.bw_impact_analysis_service import (
    BWImpactAnalysisService
)


def show_bw_dependencies(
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

        dependencies = (
            result["dependencies"]
        )

        if not dependencies:

            return (
                "No dependencies found."
            )

        answer = (
            "BW DEPENDENCY CHAIN\n\n"
        )

        first_row = dependencies[0]

        answer += (
            f"{first_row['source_object']}\n"
        )

        for item in dependencies:

            answer += (
                f"↓ {item['relationship_type']}\n\n"
            )

            answer += (
                f"{item['target_object']}\n"
            )

        return answer

    finally:

        cur.close()
        conn.close()