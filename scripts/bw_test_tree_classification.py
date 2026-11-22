# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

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

    #
    # Open RSRT
    #
    session.findById(
        "wnd[0]/tbar[0]/okcd"
    ).text = "RSRT"

    session.findById(
        "wnd[0]"
    ).sendVKey(0)

    time.sleep(2)

    #
    # Open F4
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).setFocus()

    session.findById(
        "wnd[0]"
    ).sendVKey(4)

    time.sleep(2)

    #
    # Switch to InfoAreas
    #
    session.findById(
        "wnd[1]/usr/btnINFOAREA"
    ).press()

    time.sleep(3)

    tree = session.findById(
        "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
    )

    nodes = tree.GetAllNodeKeys()

    folder_count = 0
    query_candidate_count = 0
    error_count = 0

    print()
    print("=" * 120)
    print("TREE CLASSIFICATION TEST")
    print("=" * 120)

    for node in nodes:

        try:

            text = tree.GetNodeTextByKey(
                node
            )

            children = tree.GetNodeChildrenCount(
                node
            )

            if children > 0:

                classification = "FOLDER"

                folder_count += 1

            else:

                classification = "QUERY_CANDIDATE"

                query_candidate_count += 1

            print(
                f"{node:<12}"
                f"{classification:<20}"
                f"Children={children:<5}"
                f"{text}"
            )

        except Exception as ex:

            error_count += 1

            print(
                f"{node:<12}"
                f"ERROR"
                f" -> {ex}"
            )

    print()
    print("=" * 120)
    print("SUMMARY")
    print("=" * 120)

    print(
        f"Total Nodes           : {len(nodes)}"
    )

    print(
        f"Folders               : {folder_count}"
    )

    print(
        f"Query Candidates      : {query_candidate_count}"
    )

    print(
        f"Errors                : {error_count}"
    )

finally:

    try:

        session.findById(
            "wnd[1]"
        ).close()

    except Exception:

        pass

    SAPLogoutBW.logout(
        session
    )
