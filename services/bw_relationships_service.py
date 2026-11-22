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
                    relationship_type,
                    query_name,
                    source_system,
                    created_at
                FROM bw_query_relationship
                ORDER BY
                    infoobject_name,
                    query_name
            """)

            rows = cur.fetchall()

        finally:

            cur.close()
            conn.close()

        return rows


    @staticmethod
    def create(
        infoobject_name,
        query_name
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                INSERT INTO
                bw_query_relationship
                (
                    infoobject_name,
                    query_name,
                    relationship_type
                )
                VALUES
                (
                    %s,
                    %s,
                    'USED_BY'
                )
                ON CONFLICT
                (
                    infoobject_name,
                    query_name,
                    relationship_type
                )
                DO NOTHING
            """,
            (
                infoobject_name,
                query_name
            ))

            conn.commit()

            return True

        finally:

            cur.close()
            conn.close()


    @staticmethod
    def delete(
        relationship_id
    ):

        conn = get_bw_connection()
        cur = conn.cursor()

        try:

            cur.execute("""
                DELETE
                FROM bw_query_relationship
                WHERE id = %s
            """,
            (
                relationship_id,
            ))

            conn.commit()

            return True

        finally:

            cur.close()
            conn.close()