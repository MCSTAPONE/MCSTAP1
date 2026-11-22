# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWQueryService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    id,
                    query_name,
                    owner_name,
                    info_area,
                    changed_by,
                    changed_on,
                    source_system,
                    created_at
                FROM bw_query
                ORDER BY query_name
            """)

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()