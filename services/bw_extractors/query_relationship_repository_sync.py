# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWQueryRelationshipRepositorySync:

    @staticmethod
    def sync(
        query_name,
        infoobjects
    ):

        conn = get_bw_connection()

        cur = conn.cursor()

        inserted = 0

        try:

            for infoobject in infoobjects:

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
                    infoobject,
                    query_name
                ))

                inserted += 1

            conn.commit()

            return inserted

        finally:

            cur.close()
            conn.close()