# -*- coding: utf-8 -*-

from services.bw_relationship_repository_service import (
    BWRelationshipRepositoryService
)


class BWRelationshipSyncService:

    @staticmethod
    def sync_query(
        query_name,
        infoobjects
    ):

        inserted = 0

        for infoobject in infoobjects:

            BWRelationshipRepositoryService.save_relationship(
                infoobject,
                query_name
            )

            inserted += 1

        return inserted