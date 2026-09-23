# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


def show_failed_process_chains():

    conn = get_bw_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                chain_name,
                business_area,
                status,
                impact_level,
                notes
            FROM bw_process_chain
            WHERE status = 'FAILED'
            ORDER BY
                CASE impact_level
                    WHEN 'CRITICAL' THEN 1
                    WHEN 'HIGH' THEN 2
                    WHEN 'MEDIUM' THEN 3
                    ELSE 4
                END
        """)

        rows = cur.fetchall()

        if not rows:

            return (
                "No failed process chains found."
            )

        answer = (
            "FAILED PROCESS CHAINS\n\n"
        )

        answer += (
            f"Failed Chains: "
            f"{len(rows)}\n\n"
        )

        for row in rows:

            answer += (
                f"Chain: "
                f"{row['chain_name']}\n"
            )

            answer += (
                f"Area: "
                f"{row['business_area']}\n"
            )

            answer += (
                f"Impact: "
                f"{row['impact_level']}\n"
            )

            answer += (
                f"Status: "
                f"{row['status']}\n"
            )

            answer += (
                f"Notes: "
                f"{row['notes']}\n"
            )

            answer += (
                "\n"
                + "-" * 50
                + "\n\n"
            )

        return answer

    finally:

        cur.close()
        conn.close()