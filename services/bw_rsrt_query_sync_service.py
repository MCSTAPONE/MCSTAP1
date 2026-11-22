# -*- coding: utf-8 -*-

from services.bw_extractors.rsrt_query_extractor import (
    RSRTQueryExtractor
)

from services.bw_extractors.rsrt_query_repository_sync import (
    RSRTQueryRepositorySync
)


class RSRTQuerySyncService:

    @staticmethod
    def sync(
        session
    ):

        RSRTQueryExtractor.open_rsrt(
            session
        )

        RSRTQueryExtractor.open_infoareas(
            session
        )

        nodes = (
            RSRTQueryExtractor
            .discover_nodes(
                session
            )
        )

        count = 0

        for node in nodes:

            RSRTQueryRepositorySync.save(

                node["node_key"],

                node["object_name"],

                node["child_count"],

                node["hierarchy_level"],

                node["classification"],

                node["query_candidate"]

            )

            count += 1

        return count