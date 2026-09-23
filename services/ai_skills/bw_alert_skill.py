# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


def show_bw_alerts():

    conn = get_bw_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                alert_name,
                alert_type,
                severity,
                affected_object,
                business_area,
                status,
                recommendation
            FROM bw_alerts
            ORDER BY
                CASE severity
                    WHEN 'CRITICAL' THEN 1
                    WHEN 'HIGH' THEN 2
                    WHEN 'MEDIUM' THEN 3
                    ELSE 4
                END,
                alert_name
        """)

        alerts = cur.fetchall()

        if not alerts:

            return (
                "No BW alerts found."
            )

        answer = (
            "BW ALERT DASHBOARD\n\n"
        )

        answer += (
            f"Open Alerts: "
            f"{len(alerts)}\n\n"
        )

        for alert in alerts:

            answer += (
                f"Alert: "
                f"{alert['alert_name']}\n"
            )

            answer += (
                f"Severity: "
                f"{alert['severity']}\n"
            )

            answer += (
                f"Type: "
                f"{alert['alert_type']}\n"
            )

            answer += (
                f"Affected Object: "
                f"{alert['affected_object']}\n"
            )

            answer += (
                f"Business Area: "
                f"{alert['business_area']}\n"
            )

            answer += (
                f"Status: "
                f"{alert['status']}\n"
            )

            answer += (
                f"Recommendation: "
                f"{alert['recommendation']}\n"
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