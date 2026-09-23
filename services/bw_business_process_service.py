# -*- coding: utf-8 -*-
# services/bw_business_process_service.py

from database.bw_db import get_bw_connection


class BWBusinessProcessService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT
                id,
                process_name,
                process_owner,
                business_area,
                criticality
            FROM bw_business_process
            ORDER BY id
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
            INSERT INTO bw_business_process
            (
                process_name,
                process_owner,
                business_area,
                criticality
            )
            VALUES
            (
                %s,%s,%s,%s
            )
        """,
        (
            data["process_name"],
            data["process_owner"],
            data["business_area"],
            data["criticality"]
        ))

        conn.commit()

        cur.close()
        conn.close()