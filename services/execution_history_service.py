from api.database import get_connection
from datetime import datetime


class ExecutionHistoryService:

    @staticmethod
    def create_execution(
        test_case_id,
        title,
        tdc_id,
        sdc_id,
        executed_by="SYSTEM"
    ):

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute(
                """
                INSERT INTO execution_master
                (
                    test_case_id,
                    title,
                    tdc_id,
                    sdc_id,
                    executed_by,
                    start_time,
                    execution_status
                )
                VALUES
                (
                    %s,%s,%s,%s,%s,%s,%s
                )
                RETURNING execution_id
                """,
                (
                    test_case_id,
                    title,
                    tdc_id,
                    sdc_id,
                    executed_by,
                    datetime.now(),
                    'RUNNING'
                )
            )

            execution_id = cur.fetchone()[0]

            conn.commit()

            return execution_id

        finally:
            cur.close()
            conn.close()

    @staticmethod
    def complete_execution(
        execution_id,
        status,
        start_time
    ):

        conn = get_connection()
        cur = conn.cursor()

        try:

            end_time = datetime.now()

            duration = int(
                (end_time - start_time).total_seconds()
            )

            cur.execute(
                """
                UPDATE execution_master
                   SET end_time=%s,
                       duration_seconds=%s,
                       execution_status=%s
                 WHERE execution_id=%s
                """,
                (
                    end_time,
                    duration,
                    status,
                    execution_id
                )
            )

            conn.commit()

        finally:
            cur.close()
            conn.close()
            
    @staticmethod
    def save_execution_detail(
        execution_id,
        asset_name,
        sequence_no,
        status,
        result_message
    ):

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute(
                """
                INSERT INTO execution_detail
                (
                    execution_id,
                    asset_name,
                    sequence_no,
                    execution_status,
                    result_message
                )
                VALUES
                (
                    %s,%s,%s,%s,%s
                )
                """,
                (
                    execution_id,
                    asset_name,
                    sequence_no,
                    status,
                    str(result_message)
                )
            )

            conn.commit()

        finally:
            cur.close()
            conn.close()
            
    @staticmethod
    def get_execution_history():

        conn = get_connection()
        cur = conn.cursor()

        try:

            cur.execute(
                """
                SELECT
                    execution_id,
                    test_case_id,
                    start_time,
                    end_time,
                    duration_seconds,
                    execution_status
                FROM execution_master
                ORDER BY execution_id DESC
                """
            )

            return cur.fetchall()

        finally:
            cur.close()
            conn.close()