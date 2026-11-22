# -*- coding: utf-8 -*-

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW

from services.bw_extractors.infoobject_extractor import (
    BWInfoObjectExtractor
)

from services.bw_extractors.infoobject_repository_sync import (
    BWInfoObjectRepositorySync
)

from services.bw_rsrt_query_sync_service import (
    RSRTQuerySyncService
)


class BWMetadataSyncService:

    @staticmethod
    def sync_metadata():

        session = None

        try:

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

            #
            # InfoObjects
            #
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

            infoobject_count = (
                BWInfoObjectRepositorySync
                .sync(
                    infoobjects
                )
            )

            #
            # RSRT Query Repository
            #
            rsrt_object_count = (
                RSRTQuerySyncService
                .sync(
                    session
                )
            )

            result = {

                "status":
                    "SUCCESS",

                "infoobjects_found":
                    len(
                        infoobjects
                    ),

                "infoobjects_synced":
                    infoobject_count,

                "rsrt_objects_synced":
                    rsrt_object_count
            }

            return result

        finally:

            if session:

                try:

                    SAPLogoutBW.logout(
                        session
                    )

                except Exception as error:

                    print(
                        f"BW Logout Warning: "
                        f"{error}"
                    )