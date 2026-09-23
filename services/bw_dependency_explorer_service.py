# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWDependencyExplorerService:

    @staticmethod
    def get_objects():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                id,
                bw_object_name
            FROM bw_dependency_object
            ORDER BY bw_object_name
        """)

        data = cur.fetchall()

        cur.close()
        conn.close()

        return data

    @staticmethod
    def get_relationships(object_id):

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                s.bw_object_name AS source_object,
                r.relationship_type,
                t.bw_object_name AS target_object

            FROM bw_dependency_relationship r

            JOIN bw_dependency_object s
                ON s.id = r.source_bw_object_id

            JOIN bw_dependency_object t
                ON t.id = r.target_bw_object_id

            WHERE
                s.id = %s

            ORDER BY r.id
        """, (object_id,))

        data = cur.fetchall()

        cur.close()
        conn.close()

        return data