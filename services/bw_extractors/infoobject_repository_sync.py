# -*- coding: utf-8 -*-

from services.bw_metadata_loader_service import (
    BWMetadataLoaderService
)


class BWInfoObjectRepositorySync:

    @staticmethod
    def sync(
        infoobjects
    ):

        inserted = 0

        for item in infoobjects:

            BWMetadataLoaderService.load_infoobject(
                item,
                "CHA",
                "ACT",
                "BW",
                "BW",
                item
            )

            inserted += 1

        return inserted