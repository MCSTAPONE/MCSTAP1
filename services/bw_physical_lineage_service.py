# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection


class BWPhysicalLineageService:

    @staticmethod
    def get_lineage(
        infoobject_name
    ):

        conn = get_bw_connection()

        cur = conn.cursor()

        try:

            cur.execute("""
                SELECT
                    infoobject_name,
                    query_name
                FROM bw_query_relationship
                WHERE infoobject_name = %s
                ORDER BY query_name
            """, (
                infoobject_name,
            ))

            query_rows = cur.fetchall()

            lineage = []

            for query_row in query_rows:

                query_name = (
                    query_row["query_name"]
                )

                cur.execute("""
                    SELECT
                        chain_id
                    FROM bw_process_chain_relationship
                    WHERE query_name = %s
                """, (
                    query_name,
                ))

                chain_rows = (
                    cur.fetchall()
                )

                if chain_rows:

                    for chain in chain_rows:

                        lineage.append({

                            "infoobject":
                                infoobject_name,

                            "query":
                                query_name,

                            "chain":
                                chain["chain_id"]

                        })

                else:

                    lineage.append({

                        "infoobject":
                            infoobject_name,

                        "query":
                            query_name,

                        "chain":
                            None

                    })

            return lineage

        finally:

            cur.close()
            conn.close()