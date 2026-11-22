# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWRelationshipService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    id,
                    infoobject_name,
                    query_name,
                    relationship_type,
                    source_system,
                    created_at
                FROM bw_query_relationship
                ORDER BY
                    infoobject_name,
                    query_name
            """)

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()