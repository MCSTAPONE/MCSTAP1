# -*- coding: utf-8 -*-

from services.bw_metadata_loader_service import (
    BWMetadataLoaderService
)


class BWBulkMetadataImportService:

    @staticmethod
    def import_infoobjects():

        objects = [

            {
                "infoobject_name": "0COSTCENTER",
                "object_type": "CHA",
                "object_status": "ACT",
                "owner_name": "SAP",
                "bw_application": "BW",
                "field_name": "COSTCENTER"
            }

        ]

        imported = 0

        for item in objects:

            BWMetadataLoaderService.load_infoobject(
                item["infoobject_name"],
                item["object_type"],
                item["object_status"],
                item["owner_name"],
                item["bw_application"],
                item["field_name"]
            )

            imported += 1

        return imported


    @staticmethod
    def import_queries():

        queries = [

            {
                "query_name": "ONIPO_COSTCENTER",
                "owner_name": "SAP",
                "info_area": "",
                "changed_by": "SAP",
                "changed_on": None
            },
            {
                "query_name": "ONIMO_COSTCENTER",
                "owner_name": "SAP",
                "info_area": "",
                "changed_by": "SAP",
                "changed_on": None
            },
            {
                "query_name": "OCISO_COSTCENTER",
                "owner_name": "SAP",
                "info_area": "",
                "changed_by": "SAP",
                "changed_on": None
            }

        ]

        imported = 0

        for item in queries:

            BWMetadataLoaderService.load_query(
                item["query_name"],
                item["owner_name"],
                item["info_area"],
                item["changed_by"],
                item["changed_on"]
            )

            imported += 1

        return imported


    @staticmethod
    def import_process_chains():

        chains = [

            {
                "chain_id": "AIH00011",
                "process_type": "DTP_LOAD",
                "variant_name": "BW_IMPORT"
            },
            {
                "chain_id": "AIH00005",
                "process_type": "DTP_LOAD",
                "variant_name": "BW_IMPORT"
            }

        ]

        imported = 0

        for item in chains:

            BWMetadataLoaderService.load_process_chain(
                item["chain_id"],
                item["process_type"],
                item["variant_name"]
            )

            imported += 1

        return imported