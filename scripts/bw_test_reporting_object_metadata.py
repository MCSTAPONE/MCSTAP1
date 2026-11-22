# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW


TARGET_OBJECT = "A46RMM90"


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
    print("=" * 80)
    print("REPORTING OBJECT METADATA")
    print("=" * 80)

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

    target_node = None

    #
    # Find target node dynamically
    #
    for node in nodes:

        try:

            text = tree.GetNodeTextByKey(
                node
            )

            if text == TARGET_OBJECT:

                target_node = node

                break

        except Exception:
            pass

    if not target_node:

        print(
            f"TARGET NOT FOUND: {TARGET_OBJECT}"
        )

        raise SystemExit()

    print()
    print(
        "OBJECT:",
        TARGET_OBJECT
    )

    print(
        "NODE KEY:",
        target_node
    )

    print()

    #
    # Text
    #
    try:

        print(
            "TEXT:",
            tree.GetNodeTextByKey(
                target_node
            )
        )

    except Exception as ex:

        print(
            "TEXT ERROR:",
            ex
        )

    #
    # Path
    #
    try:

        print(
            "PATH:",
            tree.GetNodePathByKey(
                target_node
            )
        )

    except Exception as ex:

        print(
            "PATH ERROR:",
            ex
        )

    #
    # ABAP Image
    #
    try:

        print(
            "ABAP IMAGE:",
            tree.GetNodeAbapImage(
                target_node
            )
        )

    except Exception as ex:

        print(
            "ABAP IMAGE ERROR:",
            ex
        )

    #
    # Folder flags
    #
    try:

        print(
            "IS FOLDER:",
            tree.IsFolder(
                target_node
            )
        )

    except Exception as ex:

        print(
            "IS FOLDER ERROR:",
            ex
        )

    try:

        print(
            "IS EXPANDABLE:",
            tree.IsFolderExpandable(
                target_node
            )
        )

    except Exception as ex:

        print(
            "IS EXPANDABLE ERROR:",
            ex
        )

    #
    # Child count
    #
    try:

        print(
            "CHILD COUNT:",
            tree.GetNodeChildrenCount(
                target_node
            )
        )

    except Exception as ex:

        print(
            "CHILD COUNT ERROR:",
            ex
        )

    #
    # Parent
    #
    try:

        print(
            "PARENT:",
            tree.GetParent(
                target_node
            )
        )

    except Exception as ex:

        print(
            "PARENT ERROR:",
            ex
        )

    #
    # Hierarchy level
    #
    try:

        print(
            "HIERARCHY LEVEL:",
            tree.GetHierarchyLevel(
                target_node
            )
        )

    except Exception as ex:

        print(
            "HIERARCHY LEVEL ERROR:",
            ex
        )

    #
    # Item columns
    #
    print()
    print("=" * 80)
    print("COLUMN NAMES")
    print("=" * 80)

    try:

        columns = tree.GetColumnNames()

        for col in columns:

            print(
                "COLUMN:",
                col
            )

            try:

                value = tree.GetItemText(
                    target_node,
                    col
                )

                print(
                    "VALUE:",
                    value
                )

            except Exception as ex:

                print(
                    "VALUE ERROR:",
                    ex
                )

            print()

    except Exception as ex:

        print(
            "COLUMN DISCOVERY ERROR:",
            ex
        )

    print()
    print("=" * 80)
    print("TEST COMPLETE")
    print("=" * 80)

finally:

    try:

        if session.Children.Count > 1:

            try:

                session.findById(
                    "wnd[1]"
                ).close()

            except Exception:
                pass

    except Exception:
        pass

    SAPLogoutBW.logout(
        session
    )