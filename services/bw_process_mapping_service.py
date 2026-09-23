# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWProcessMappingService:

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
    def get_processes():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                id,
                process_name
            FROM bw_business_process
            ORDER BY id
        """)

        data = cur.fetchall()

        cur.close()
        conn.close()

        return data

    @staticmethod
    def get_all():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT

                m.id,

                o.bw_object_name,

                p.process_name,

                p.process_owner,

                m.impact_level

            FROM bw_object_process_mapping m

            JOIN bw_dependency_object o
                ON o.id = m.bw_object_id

            JOIN bw_business_process p
                ON p.id = m.process_id

            ORDER BY m.id
        """)

        data = cur.fetchall()

        cur.close()
        conn.close()

        return data

    @staticmethod
    def create(data):

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO bw_object_process_mapping
            (
                bw_object_id,
                process_id,
                impact_level
            )
            VALUES
            (
                %s,
                %s,
                %s
            )
        """,
        (
            data["bw_object_id"],
            data["process_id"],
            data["impact_level"]
        ))

        conn.commit()

        cur.close()
        conn.close()

        return True