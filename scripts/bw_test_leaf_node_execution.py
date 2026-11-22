# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from database.bw_db import get_bw_connection

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW


system_data = {
    "sap_logon_entry": "B4D - BW Razvoje",
    "client": "400",
    "language": "EN",
    "environment": "BW",
    "sdc_name": "BW"
}


def get_candidates():

    conn = get_bw_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            node_key,
            object_name
        FROM
            bw_rsrt_query
        WHERE
            node_type = 'QUERY_CANDIDATE'
        ORDER BY
            object_name
        LIMIT 10
        """
    )

    rows = cur.fetchall()

    cur.close()

    conn.close()

    return rows


client = SAPClient(
    system_data
)

session = client.attach_to_sap()

login = SAPLogin(
    session,
    system_data
)

try:

    login.login()

    candidates = get_candidates()

    print()
    print("=" * 120)
    print("LEAF NODE EXECUTION TEST")
    print("=" * 120)

    for node_key, object_name in candidates:

        try:

            #
            # Go to RSRT
            #
            session.findById(
                "wnd[0]/tbar[0]/okcd"
            ).text = "RSRT"

            session.findById(
                "wnd[0]"
            ).sendVKey(0)

            time.sleep(2)

            #
            # Load object
            #
            session.findById(
                "wnd[0]/usr/ctxtGENUNIID"
            ).text = object_name

            time.sleep(1)

            status = "UNKNOWN"

            try:

                session.findById(
                    "wnd[0]/usr/cntlCONTAINER_TOOLBAR_1/shellcont/shell"
                ).pressButton(
                    "GO"
                )

                time.sleep(3)

                status = "EXECUTION_POSSIBLE"

            except Exception:

                status = "EXECUTION_FAILED"

            print(
                f"{node_key:<12}"
                f"{status:<25}"
                f"{object_name}"
            )

        except Exception as ex:

            print(
                f"{node_key:<12}"
                f"ERROR"
                f" -> {ex}"
            )

    print()
    print("=" * 120)
    print("TEST FINISHED")
    print("=" * 120)

finally:

    SAPLogoutBW.logout(
        session
    )