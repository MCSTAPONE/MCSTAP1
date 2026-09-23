# -*- coding: utf-8 -*-

from api.database import get_connection


class BusinessAreaGovernanceService:

    def get_business_area_summary(self):
        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute("""
                SELECT
                    fm.business_area,

                    COUNT(DISTINCT fm.flow_id) AS process_count,

                    COUNT(
                        DISTINCT CASE
                            WHEN fm.criticality='HIGH'
                            THEN fm.flow_id
                        END
                    ) AS critical_processes

                FROM flow_master fm

                WHERE fm.business_area IS NOT NULL
                AND fm.business_area <> ''

                GROUP BY fm.business_area

                ORDER BY fm.business_area
            """)
            rows = cur.fetchall()
        finally:
            cur.close()
            conn.close()

        result = []

        for row in rows:
            business_area = row[0]
            process_count = row[1]
            critical_count = row[2]

            coverage = 0

            if process_count > 0:
                coverage = round(
                    ((process_count - critical_count) / process_count) * 100,
                    0
                )

            if coverage >= 80:
                status = "🟢 READY"

            elif coverage >= 50:
                status = "🟡 MONITOR"

            else:
                status = "🔴 CRITICAL"

            result.append({
                "business_area": business_area,
                "process_count": process_count,
                "critical_processes": critical_count,
                "coverage": coverage,
                "status": status
            })

        return result