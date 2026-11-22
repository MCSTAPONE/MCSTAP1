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


def load_repository_objects():

    conn = get_bw_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            id,
            object_name
        FROM
            bw_rsrt_query
        ORDER BY
            object_name
        """
    )

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows


def update_repository(
    record_id,
    child_count,
    icon_name,
    object_type
):

    conn = get_bw_connection()

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE bw_rsrt_query
        SET
            child_count = %s,
            icon_name = %s,
            object_type = %s,
            last_classified_at = NOW()
        WHERE
            id = %s
        """,
        (
            child_count,
            icon_name,
            object_type,
            record_id
        )
    )

    conn.commit()

    cur.close()
    conn.close()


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
    # RSRT
    #
    session.findById(
        "wnd[0]/tbar[0]/okcd"
    ).text = "RSRT"

    session.findById(
        "wnd[0]"
    ).sendVKey(0)

    time.sleep(2)

    #
    # F4
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).setFocus()

    session.findById(
        "wnd[0]"
    ).sendVKey(4)

    time.sleep(2)

    #
    # INFOAREAS
    #
    session.findById(
        "wnd[1]/usr/btnINFOAREA"
    ).press()

    time.sleep(3)

    tree = session.findById(
        "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
    )

    nodes = tree.GetAllNodeKeys()

    repository_objects = (
        load_repository_objects()
    )

    print()
    print("=" * 120)
    print("REPOSITORY METADATA ENRICHMENT")
    print("=" * 120)

    updated = 0
    not_found = 0

    for row in repository_objects:

        record_id = row["id"]

        object_name = row["object_name"]

        found_node = None

        for node in nodes:

            try:

                text = (
                    tree.GetNodeTextByKey(
                        node
                    )
                )

                if text == object_name:

                    found_node = node

                    break

            except Exception:

                pass

        if not found_node:

            not_found += 1

            print(
                f"NOT FOUND -> {object_name}"
            )

            continue

        #
        # CHILD COUNT
        #
        try:

            child_count = (
                tree.GetNodeChildrenCount(
                    found_node
                )
            )

        except Exception:

            child_count = None

        #
        # ABAP IMAGE
        #
        try:

            icon_name = (
                tree.GetNodeAbapImage(
                    found_node
                )
            )

        except Exception:

            icon_name = None

        #
        # OBJECT TYPE
        #
        if icon_name == "@6G@":

            object_type = (
                "HIERARCHY_NODE"
            )

        elif icon_name == "@A7@":

            object_type = (
                "REPORTING_OBJECT"
            )

        elif icon_name == "@81@":

            object_type = (
                "MASTER_DATA_OBJECT"
            )

        else:

            object_type = (
                "UNKNOWN"
            )

        update_repository(
            record_id,
            child_count,
            icon_name,
            object_type
        )

        updated += 1

        print(
            f"{object_type:<25}"
            f"{str(icon_name):<10}"
            f"{object_name}"
        )

    print()
    print("=" * 120)
    print("SUMMARY")
    print("=" * 120)

    print(
        f"Updated    : {updated}"
    )

    print(
        f"Not Found  : {not_found}"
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