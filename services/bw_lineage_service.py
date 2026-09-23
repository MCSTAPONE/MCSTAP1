# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWLineageService:

    @staticmethod
    def get_lineage(
        source_object_name
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                WITH RECURSIVE lineage AS (

                    SELECT
                        source_object_name,
                        target_object_name,
                        relationship_type,
                        1 level

                    FROM bw_metadata_relationship

                    WHERE source_object_name = %s

                    UNION ALL

                    SELECT
                        r.source_object_name,
                        r.target_object_name,
                        r.relationship_type,
                        l.level + 1

                    FROM bw_metadata_relationship r

                    JOIN lineage l
                      ON l.target_object_name =
                         r.source_object_name
                )

                SELECT *
                FROM lineage
                ORDER BY level
            """, (
                source_object_name,
            ))

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()