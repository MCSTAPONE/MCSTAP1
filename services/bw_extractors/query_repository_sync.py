# -*- coding: utf-8 -*-

from services.bw_metadata_loader_service import (
    BWMetadataLoaderService
)


class BWQueryRepositorySync:

    @staticmethod
    def sync(
        queries
    ):

        inserted = 0

        for query in queries:

            BWMetadataLoaderService.load_query(
                query,
                "BW",
                "",
                "BW",
                None
            )

            inserted += 1

        return inserted