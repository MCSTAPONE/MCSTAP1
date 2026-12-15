"""Read execution history from either supported PostgreSQL schema."""


def execution_source(cursor):
    cursor.execute("SELECT to_regclass('execution_master') IS NOT NULL")
    if cursor.fetchone()[0]:
        return "execution_master"
    return """(
        SELECT r.execution_id,
               COALESCE(t.test_case_id::text, r.test_case_db_id::text) AS test_case_id,
               r.started_at AS start_time, r.ended_at AS end_time,
               EXTRACT(EPOCH FROM (r.ended_at - r.started_at))::integer AS duration_seconds,
               r.execution_status
        FROM test_execution_runs r
        LEFT JOIN test_cases t ON t.id = r.test_case_db_id
    ) AS runs"""
