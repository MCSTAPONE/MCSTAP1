# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWRelationshipService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                r.id,

                s.bw_object_name AS source_object,

                r.relationship_type,

                t.bw_object_name AS target_object

            FROM bw_dependency_relationship r

            JOIN bw_dependency_object s
                ON s.id = r.source_bw_object_id

            JOIN bw_dependency_object t
                ON t.id = r.target_bw_object_id

            ORDER BY r.id
        """)

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return rows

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

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return rows

    @staticmethod
    def create(data):

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO bw_dependency_relationship
            (
                source_bw_object_id,
                target_bw_object_id,
                relationship_type
            )
            VALUES
            (
                %s,
                %s,
                %s
            )
        """,
        (
            data["source_bw_object_id"],
            data["target_bw_object_id"],
            data["relationship_type"]
        ))

        conn.commit()

        cur.close()
        conn.close()

        return True
    
    @staticmethod
    def delete(relationship_id):

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            DELETE
            FROM bw_dependency_relationship
            WHERE id = %s
        """, (relationship_id,))

        conn.commit()

        cur.close()
        conn.close()

        return True