# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW


TEST_OBJECTS = [

    "A54R Material Stock and movements",
    "A54R Goods Movement Quantity",

    "A46RMM90",
    "A46RMM14",

    "General Ledger: Line Items",

    "Material",
    "Country",

    "Podravka - Finance",
    "Billing (SD-BIL)",

    "A52R Purchasing Invoices"
]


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
    # InfoAreas
    #
    session.findById(
        "wnd[1]/usr/btnINFOAREA"
    ).press()

    time.sleep(3)

    tree = session.findById(
        "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
    )

    nodes = tree.GetAllNodeKeys()

    print()
    print("=" * 120)
    print("NODE SIGNATURE CATALOG")
    print("=" * 120)

    for target_object in TEST_OBJECTS:

        print()
        print("-" * 120)

        print(
            f"TARGET: {target_object}"
        )

        found_node = None

        for node in nodes:

            try:

                text = tree.GetNodeTextByKey(
                    node
                )

                if text == target_object:

                    found_node = node

                    break

            except Exception:
                pass

        if not found_node:

            print(
                "STATUS: NOT FOUND"
            )

            continue

        print(
            "NODE KEY:",
            found_node
        )

        try:

            print(
                "TEXT:",
                tree.GetNodeTextByKey(
                    found_node
                )
            )

        except Exception as ex:

            print(
                "TEXT ERROR:",
                ex
            )

        try:

            print(
                "PATH:",
                tree.GetNodePathByKey(
                    found_node
                )
            )

        except Exception as ex:

            print(
                "PATH ERROR:",
                ex
            )

        try:

            print(
                "ABAP IMAGE:",
                tree.GetNodeAbapImage(
                    found_node
                )
            )

        except Exception as ex:

            print(
                "ABAP IMAGE ERROR:",
                ex
            )

        try:

            print(
                "IS FOLDER:",
                tree.IsFolder(
                    found_node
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
                    found_node
                )
            )

        except Exception as ex:

            print(
                "IS EXPANDABLE ERROR:",
                ex
            )

        try:

            print(
                "CHILDREN:",
                tree.GetNodeChildrenCount(
                    found_node
                )
            )

        except Exception as ex:

            print(
                "CHILDREN ERROR:",
                ex
            )

    print()
    print("=" * 120)
    print("CATALOG COMPLETE")
    print("=" * 120)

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