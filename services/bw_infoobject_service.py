# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWInfoObjectService:

    @staticmethod
    def get_all():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    id,
                    infoobject_name,
                    object_type,
                    object_status,
                    owner_name,
                    bw_application,
                    field_name,
                    source_system,
                    created_at
                FROM bw_infoobject
                ORDER BY infoobject_name
            """)

            return cur.fetchall()

        finally:

            cur.close()
            conn.close()