# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW

from database.bw_db import get_bw_connection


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

    print()
    print("=" * 120)
    print("TREE CLASSIFICATION SYNC")
    print("=" * 120)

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
    # Open F4 Help
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).setFocus()

    session.findById(
        "wnd[0]"
    ).sendVKey(4)

    time.sleep(2)

    #
    # Open InfoAreas
    #
    session.findById(
        "wnd[1]/usr/btnINFOAREA"
    ).press()

    time.sleep(3)

    tree = session.findById(
        "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
    )

    nodes = tree.GetAllNodeKeys()

    conn = get_bw_connection()

    cur = conn.cursor()

    total_nodes = 0
    folder_count = 0
    query_candidate_count = 0
    error_count = 0

    for node in nodes:

        try:

            object_name = (
                tree.GetNodeTextByKey(node)
            )

            children_count = (
                tree.GetNodeChildrenCount(node)
            )

            if children_count > 0:

                node_type = "FOLDER"

                query_candidate = False

                folder_count += 1

            else:

                node_type = "QUERY_CANDIDATE"

                query_candidate = True

                query_candidate_count += 1

            cur.execute(
                """
                UPDATE bw_rsrt_query
                SET
                    node_type = %s,
                    query_candidate = %s
                WHERE
                    node_key = %s
                """,
                (
                    node_type,
                    query_candidate,
                    node
                )
            )

            total_nodes += 1

            print(
                f"{node:<12}"
                f"{node_type:<20}"
                f"Children={children_count:<5}"
                f"{object_name}"
            )

        except Exception as ex:

            error_count += 1

            print(
                f"{node:<12}"
                f"ERROR -> {ex}"
            )

    conn.commit()

    print()
    print("=" * 120)
    print("SUMMARY")
    print("=" * 120)

    print(
        f"Total Nodes       : {total_nodes}"
    )

    print(
        f"Folders           : {folder_count}"
    )

    print(
        f"Query Candidates  : {query_candidate_count}"
    )

    print(
        f"Errors            : {error_count}"
    )

    cur.close()

    conn.close()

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