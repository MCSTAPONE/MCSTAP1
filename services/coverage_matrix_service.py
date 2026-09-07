# -*- coding: utf-8 -*-

from api.database import get_connection


class CoverageMatrixService:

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
                WHERE ter.execution_status='SUCCESS'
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
        
    def get_plan_coverage(self):

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    tp.plan_id,
                    tp.plan_name,

                    COUNT(DISTINCT tpc.test_case_id) AS assigned,

                    COUNT(
                        DISTINCT CASE
                            WHEN ter.execution_status = 'SUCCESS'
                            THEN tpc.test_case_id
                        END
                    ) AS executed

                FROM test_plan_master tp

                LEFT JOIN test_plan_case tpc
                    ON tp.plan_id = tpc.plan_id

                LEFT JOIN test_cases tc
                    ON tpc.test_case_id = tc.test_case_id

                LEFT JOIN test_execution_runs ter
                    ON tc.id = ter.test_case_db_id

                GROUP BY
                    tp.plan_id,
                    tp.plan_name

                ORDER BY
                    tp.plan_id
            """)

            rows = cur.fetchall()

        finally:

            cur.close()
            conn.close()

        coverage_rows = []

        for row in rows:

            assigned = row[2] or 0
            executed = row[3] or 0

            coverage = 0

            if assigned > 0:
                coverage = round(
                    (executed / assigned) * 100,
                    2
                )

            if coverage >= 80:
                status = "🟢 READY"
            elif coverage >= 50:
                status = "🟡 PARTIAL"
            else:
                status = "🔴 NOT READY"

            coverage_rows.append({
                "plan_id": row[0],
                "plan_name": row[1],
                "assigned": assigned,
                "executed": executed,
                "coverage": coverage,
                "status": status
            })

        return coverage_rows
    
    def get_strategy_coverage(self):

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    sm.strategy_id,
                    sm.strategy_name,

                    COUNT(DISTINCT tp.plan_id) AS plans,

                    COUNT(DISTINCT tpc.test_case_id) AS assigned,

                    COUNT(
                        DISTINCT CASE
                            WHEN ter.execution_status = 'SUCCESS'
                            THEN tpc.test_case_id
                        END
                    ) AS executed

                FROM strategy_master sm

                LEFT JOIN test_plan_master tp
                    ON sm.strategy_id = tp.strategy_id

                LEFT JOIN test_plan_case tpc
                    ON tp.plan_id = tpc.plan_id

                LEFT JOIN test_cases tc
                    ON tpc.test_case_id = tc.test_case_id

                LEFT JOIN test_execution_runs ter
                    ON tc.id = ter.test_case_db_id

                GROUP BY
                    sm.strategy_id,
                    sm.strategy_name

                ORDER BY
                    sm.strategy_id
            """)

            rows = cur.fetchall()

        finally:

            cur.close()
            conn.close()

        strategy_rows = []

        for row in rows:

            assigned = row[3] or 0
            executed = row[4] or 0

            coverage = 0

            if assigned > 0:
                coverage = round(
                    (executed / assigned) * 100,
                    2
                )

            if coverage >= 80:
                status = "🟢 READY"
            elif coverage >= 50:
                status = "🟡 PARTIAL"
            else:
                status = "🔴 NOT READY"

            strategy_rows.append({
                "strategy_id": row[0],
                "strategy_name": row[1],
                "plans": row[2],
                "assigned": assigned,
                "executed": executed,
                "coverage": coverage,
                "status": status
            })

        return strategy_rows
