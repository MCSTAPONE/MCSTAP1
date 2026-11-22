# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWRepositoryExplorerService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute(
                """
                SELECT
                    id,
                    node_key,
                    object_name,
                    object_type,
                    icon_name,
                    child_count,
                    source_system,
                    last_classified_at
                FROM bw_rsrt_query
                ORDER BY object_name
                """
            )

            rows = cur.fetchall()

            return rows

        finally:

            cur.close()
            conn.close()