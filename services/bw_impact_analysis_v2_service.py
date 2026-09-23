# -*- coding: utf-8 -*-

from services.bw_lineage_service import (
    BWLineageService
)


class BWImpactAnalysisV2Service:

    @staticmethod
    def analyze(
        infoobject_name
    ):

        lineage = (
            BWLineageService
            .get_lineage(
                infoobject_name
            )
        )

        queries = []
        process_chains = []

        for row in lineage:

            if row["target_object_name"].startswith(
                "ON"
            ):

                queries.append(
                    row["target_object_name"]
                )

            elif row["target_object_name"].startswith(
                "AIH"
            ):

                process_chains.append(
                    row["target_object_name"]
                )

        return {

            "infoobject":
                infoobject_name,

            "query_count":
                len(queries),

            "process_chain_count":
                len(process_chains),

            "queries":
                sorted(
                    list(set(queries))
                ),

            "process_chains":
                sorted(
                    list(set(process_chains))
                )
        }
        