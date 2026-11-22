# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWRelationshipRepositoryService:

    @staticmethod
    def save_relationship(
        infoobject_name,
        query_name
    ):

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute(
                """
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
                )
            )

            conn.commit()

        finally:

            cur.close()
            conn.close()


    @staticmethod
    def delete_all():

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute(
                """
                DELETE
                FROM bw_query_relationship
                """
            )

            conn.commit()

        finally:

            cur.close()
            conn.close()