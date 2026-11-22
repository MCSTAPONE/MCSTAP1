# -*- coding: utf-8 -*-

from services.bw_query_service import (
    BWQueryService
)

from services.bw_extractors.query_relationship_extractor import (
    BWQueryRelationshipExtractor
)

from services.bw_extractors.query_relationship_repository_sync import (
    BWQueryRelationshipRepositorySync
)


class BWQueryRelationshipSyncService:

    @staticmethod
    def sync():

        rows = (
            BWQueryService
            .get_all()
        )

        query_count = 0
        relationship_count = 0

        for row in rows:

            query_name = (
                row["query_name"]
            )

            print(
                f"Processing query: "
                f"{query_name}"
            )

            infoobjects = (
                BWQueryRelationshipExtractor
                .extract_query_relationships(
                    query_name
                )
            )

            inserted = (
                BWQueryRelationshipRepositorySync
                .sync(
                    query_name,
                    infoobjects
                )
            )

            query_count += 1
            relationship_count += inserted

        return {

            "status":
                "SUCCESS",

            "queries_processed":
                query_count,

            "relationships_created":
                relationship_count
        }