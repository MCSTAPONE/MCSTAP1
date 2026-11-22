# -*- coding: utf-8 -*-

from services.bw_physical_lineage_service import (
    BWPhysicalLineageService
)


class BWPhysicalImpactService:

    @staticmethod
    def analyze(
        infoobject_name
    ):

        lineage = (
            BWPhysicalLineageService
            .get_lineage(
                infoobject_name
            )
        )

        queries = []

        process_chains = []

        for row in lineage:

            queries.append(
                row["query"]
            )

            if row["chain"]:

                process_chains.append(
                    row["chain"]
                )

        return {

            "infoobject":
                infoobject_name,

            "query_count":
                len(
                    set(
                        queries
                    )
                ),

            "process_chain_count":
                len(
                    set(
                        process_chains
                    )
                ),

            "queries":
                sorted(
                    list(
                        set(
                            queries
                        )
                    )
                ),

            "process_chains":
                sorted(
                    list(
                        set(
                            process_chains
                        )
                    )
                )
        }