# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


def get_bw_health_status():

    conn = get_bw_connection()
    cur = conn.cursor()

    try:

        cur.execute("""
            SELECT
                COUNT(*) AS count
            FROM bw_alerts
            WHERE severity = 'CRITICAL'
            AND status = 'OPEN'
        """)
        critical_count = cur.fetchone()["count"]

        cur.execute("""
            SELECT
                COUNT(*) AS count
            FROM bw_alerts
            WHERE severity = 'HIGH'
              AND status = 'OPEN'
        """)
        high_count = cur.fetchone()["count"]

        cur.execute("""
            SELECT
                COUNT(*) AS count
            FROM bw_alerts
            WHERE severity = 'MEDIUM'
              AND status = 'OPEN'
        """)
        medium_count = cur.fetchone()["count"]

        cur.execute("""
            SELECT
                COUNT(DISTINCT business_area) AS count
            FROM bw_alerts
            WHERE status = 'OPEN'
        """)
        area_count = cur.fetchone()["count"]

        cur.execute("""
            SELECT
                COUNT(DISTINCT affected_object) AS count
            FROM bw_alerts
            WHERE status = 'OPEN'
        """)
        object_count = cur.fetchone()["count"]

        health_score = 100

        health_score -= critical_count * 20
        health_score -= high_count * 10
        health_score -= medium_count * 5

        if health_score < 0:
            health_score = 0

        if critical_count > 0:
            status = "CRITICAL"
        elif high_count > 0:
            status = "WARNING"
        else:
            status = "HEALTHY"

        answer = (
            "BW HEALTH STATUS\n\n"
        )

        answer += (
            f"Overall Status: {status}\n\n"
        )

        answer += (
            f"Health Score: {health_score}%\n\n"
        )

        answer += (
            f"Critical Alerts: {critical_count}\n"
        )

        answer += (
            f"High Alerts: {high_count}\n"
        )

        answer += (
            f"Medium Alerts: {medium_count}\n\n"
        )

        answer += (
            f"Affected Objects: {object_count}\n"
        )

        answer += (
            f"Business Areas: {area_count}\n\n"
        )

        answer += (
            "Assessment:\n"
        )

        if status == "CRITICAL":

            answer += (
                "Executive reporting chain is "
                "currently at risk.\n\n"
            )

        elif status == "WARNING":

            answer += (
                "BW platform requires attention.\n\n"
            )

        else:

            answer += (
                "No significant issues detected.\n\n"
            )

        answer += (
            "Recommendation:\n"
            "- Review open alerts\n"
            "- Validate impacted reports\n"
            "- Monitor process chains"
        )

        return answer

    finally:

        cur.close()
        conn.close()
