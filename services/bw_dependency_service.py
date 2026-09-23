# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWDependencyService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                id,
                bw_object_name,
                bw_object_type,
                owner,
                criticality,
                status
            FROM bw_dependency_object
            ORDER BY bw_object_name
        """)

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return rows

    @staticmethod
    def get_by_id(object_id):

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT *
            FROM bw_dependency_object
            WHERE id = %s
        """, (object_id,))

        row = cur.fetchone()

        cur.close()
        conn.close()

        return row

    @staticmethod
    def create(data):

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO bw_dependency_object
            (
                bw_object_name,
                bw_object_type,
                description,
                owner,
                criticality,
                status,
                created_by
            )
            VALUES
            (
                %s,%s,%s,%s,%s,%s,%s
            )
        """,
        (
            data["bw_object_name"],
            data["bw_object_type"],
            data.get("description"),
            data.get("owner"),
            data.get("criticality"),
            "ACTIVE",
            "SYSTEM"
        ))

        conn.commit()

        cur.close()
        conn.close()

        return True