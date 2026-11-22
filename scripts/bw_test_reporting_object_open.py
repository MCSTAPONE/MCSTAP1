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

client = SAPClient(system_data)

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

    target_node = None

    for node in nodes:

        try:

            text = tree.GetNodeTextByKey(node)

            if text == TARGET_OBJECT:

                target_node = node

                break

        except Exception:
            pass

    print()
    print("=" * 80)
    print("REPORTING OBJECT OPEN TEST")
    print("=" * 80)

    print(
        "OBJECT:",
        TARGET_OBJECT
    )

    print(
        "NODE:",
        target_node
    )

    if target_node:

        tree.SelectNode(
            target_node
        )

        time.sleep(2)

        tree.DoubleClickNode(
            target_node
        )

        time.sleep(5)

        print()
        print(
            "DOUBLE CLICK EXECUTED"
        )

        print(
            "Current Window Count:",
            session.Children.Count
        )

    else:

        print(
            "OBJECT NOT FOUND"
        )

finally:

    try:
        session.findById(
            "wnd[1]"
        ).close()
    except:
        pass

    SAPLogoutBW.logout(
        session
    )