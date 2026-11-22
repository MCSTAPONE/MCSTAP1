# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWProcessChainRelationshipService:

    @staticmethod
    def create_relationship(
        query_name,
        chain_id
    ):

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                INSERT INTO
                bw_process_chain_relationship
                (
                    query_name,
                    chain_id,
                    relationship_type
                )
                VALUES
                (
                    %s,
                    %s,
                    'EXECUTED_BY'
                )
                ON CONFLICT
                (
                    query_name,
                    chain_id,
                    relationship_type
                )
                DO NOTHING
            """,
            (
                query_name,
                chain_id
            ))

            conn.commit()

        finally:

            cur.close()
            conn.close()