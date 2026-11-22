# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWReportingObjectValidationService:

    @staticmethod
    def get_reporting_objects():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute(
                """
                SELECT
                    id,
                    object_name,
                    icon_name,
                    object_type
                FROM
                    bw_rsrt_query
                WHERE
                    object_type = 'REPORTING_OBJECT'
                ORDER BY
                    object_name
                """
            )

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()