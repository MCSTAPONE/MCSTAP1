# -*- coding: utf-8 -*-

from api.database import get_connection


class CoverageService:

    def get_coverage_summary(self):

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT COUNT(*)
                FROM strategy_master
            """)
            strategies = cur.fetchone()[0]

            cur.execute("""
                SELECT COUNT(*)
                FROM test_plan_master
            """)
            plans = cur.fetchone()[0]

            cur.execute("""
                SELECT COUNT(*)
                FROM test_plan_case
            """)
            assigned_cases = cur.fetchone()[0]

            cur.execute("""
                SELECT COUNT(DISTINCT tpc.test_case_id)
                FROM test_plan_case tpc
                JOIN test_cases tc
                    ON tpc.test_case_id = tc.test_case_id
                JOIN test_execution_runs ter
                    ON tc.id = ter.test_case_db_id
                WHERE ter.execution_status = 'SUCCESS'
            """)
            executed_cases = cur.fetchone()[0]

        finally:

            cur.close()
            conn.close()

        coverage = 0

        if assigned_cases > 0:
            coverage = round(
                (executed_cases / assigned_cases) * 100,
                2
            )

        if coverage >= 80:
            release_status = "READY"
        elif coverage >= 50:
            release_status = "AMBER"
        else:
            release_status = "NOT READY"

        return {
            "strategies": strategies,
            "plans": plans,
            "assigned_cases": assigned_cases,
            "executed_cases": executed_cases,
            "coverage": coverage,
            "release_status": release_status
        }