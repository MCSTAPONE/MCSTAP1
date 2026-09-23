# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWDependencyRepositoryService:

    @staticmethod
    def get_dependencies(
        source_object_name
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    source_object_type,
                    source_object_name,
                    target_object_type,
                    target_object_name,
                    relationship_type
                FROM bw_metadata_relationship
                WHERE source_object_name = %s
                ORDER BY
                    target_object_name
            """, (
                source_object_name,
            ))

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()
