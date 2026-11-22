# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class RSRTQueryRepositorySync:

    @staticmethod
    def save(
        node_key,
        object_name,
        child_count,
        hierarchy_level,
        classification,
        query_candidate
    ):

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute(
                """
                INSERT INTO
                bw_rsrt_query
                (
                    node_key,
                    object_name,
                    child_count,
                    hierarchy_level,
                    classification,
                    query_candidate,
                    last_classified_at
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    NOW()
                )
                ON CONFLICT
                (
                    node_key
                )
                DO UPDATE
                SET
                    object_name = EXCLUDED.object_name,
                    child_count = EXCLUDED.child_count,
                    hierarchy_level = EXCLUDED.hierarchy_level,
                    classification = EXCLUDED.classification,
                    query_candidate = EXCLUDED.query_candidate,
                    last_classified_at = NOW()
                """,
                (
                    node_key,
                    object_name,
                    child_count,
                    hierarchy_level,
                    classification,
                    query_candidate
                )
            )

            conn.commit()

        finally:

            cur.close()
            conn.close()