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
    print("REPORTING OBJECT SELECTION TEST")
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

    target_node = None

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

    print(
        "OBJECT:",
        TARGET_OBJECT
    )

    print(
        "NODE:",
        target_node
    )

    if not target_node:

        print(
            "TARGET OBJECT NOT FOUND"
        )

        raise SystemExit()

    #
    # Select object
    #
    tree.SelectNode(
        target_node
    )

    time.sleep(1)

    tree.DoubleClickNode(
        target_node
    )

    time.sleep(2)

    #
    # Try OK button
    #
    try:

        session.findById(
            "wnd[1]/usr/btnOK"
        ).press()

        print(
            "OK button pressed."
        )

    except Exception as ex:

        print(
            "OK BUTTON ERROR:",
            ex
        )

    time.sleep(3)

    print()
    print("=" * 80)
    print("RSRT FIELD CHECK")
    print("=" * 80)

    try:

        genuniid = session.findById(
            "wnd[0]/usr/ctxtGENUNIID"
        ).text

        print(
            "GENUNIID:",
            genuniid
        )

        if genuniid:

            print()
            print(
                "SUCCESS: VALUE TRANSFERRED TO RSRT"
            )

        else:

            print()
            print(
                "NO VALUE TRANSFERRED"
            )

    except Exception as ex:

        print(
            "FIELD READ ERROR:",
            ex
        )

    print()
    print("=" * 80)
    print("TEST FINISHED")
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