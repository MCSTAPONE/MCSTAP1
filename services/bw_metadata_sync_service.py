# -*- coding: utf-8 -*-

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin

from services.bw_extractors.infoobject_extractor import (
    BWInfoObjectExtractor
)

from services.bw_extractors.infoobject_repository_sync import (
    BWInfoObjectRepositorySync
)


class BWMetadataSyncService:

    @staticmethod
    def sync_infoobjects():

        system_data = {

            "sap_logon_entry":
                "B4D - BW Razvoje",

            "client":
                "400",

            "language":
                "EN",

            "environment":
                "BW",

            "sdc_name":
                "BW"
        }

        client = SAPClient(
            system_data
        )

        session = (
            client.attach_to_sap()
        )

        login = SAPLogin(
            session,
            system_data
        )

        login.login()

        BWInfoObjectExtractor.open_rsdiobj(
            session
        )

        BWInfoObjectExtractor.execute_rsdiobj(
            session
        )

        infoobjects = (
            BWInfoObjectExtractor
            .extract_infoobjects(
                session
            )
        )

        inserted = (
            BWInfoObjectRepositorySync
            .sync(
                infoobjects
            )
        )

        return {

            "inserted": inserted,

            "records": len(infoobjects),

            "status": "SUCCESS"
        }