# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin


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

login.login()

session.findById(
    "wnd[0]/tbar[0]/okcd"
).text = "RSRT"

session.findById(
    "wnd[0]"
).sendVKey(0)

time.sleep(2)

session.findById(
    "wnd[0]/usr/ctxtGENUNIID"
).setFocus()

session.findById(
    "wnd[0]"
).sendVKey(4)

time.sleep(3)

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

        if text == "A46RMM90":

            target_node = node
            break

    except Exception:
        pass

print()
print("=" * 80)
print("NODE ITEM ANALYSIS")
print("=" * 80)

print("Node Key :", target_node)
print("Node Text:", tree.GetNodeTextByKey(target_node))

print()

methods = [
    "GetNodeItemHeaders",
    "GetColumnNames",
    "GetColumnTitles"
]

for method_name in methods:

    try:

        method = getattr(
            tree,
            method_name
        )

        result = method(
            target_node
        ) if method_name == "GetNodeItemHeaders" else method()

        print()
        print(method_name)
        print(result)

    except Exception as ex:

        print()
        print(method_name)
        print("ERROR:", ex)

print()
print("=" * 80)
print("TEST FINISHED")
print("=" * 80)