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


client = SAPClient(
    system_data
)

session = client.attach_to_sap()

login = SAPLogin(
    session,
    system_data
)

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
# Open Query F4
#
session.findById(
    "wnd[0]/usr/ctxtGENUNIID"
).setFocus()

session.findById(
    "wnd[0]"
).sendVKey(4)

time.sleep(3)


#
# Switch History -> InfoAreas
#
session.findById(
    "wnd[1]/usr/btnINFOAREA"
).press()

time.sleep(3)


#
# Tree
#
tree = session.findById(
    "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
)

nodes = tree.GetAllNodeKeys()

print()
print("=" * 120)
print("SPRINT 7 CLASSIFICATION VERIFICATION")
print("=" * 120)

print(
    "Total Nodes:",
    len(nodes)
)

counter = 0

for node in nodes:

    try:
        text = tree.GetNodeTextByKey(node)
    except Exception:
        text = ""

    try:
        child_count = tree.GetNodeChildrenCount(node)
    except Exception:
        child_count = None

    try:
        is_folder = tree.IsFolder(node)
    except Exception:
        is_folder = None

    try:
        level = tree.GetHierarchyLevel(node)
    except Exception:
        level = None

    print()

    print(
        "Node Key      :",
        node
    )

    print(
        "Node Text     :",
        text
    )

    print(
        "Child Count   :",
        child_count
    )

    print(
        "Is Folder     :",
        is_folder
    )

    print(
        "Hierarchy Lvl :",
        level
    )

    print("-" * 120)

    counter += 1

    if counter >= 25:
        break

print()
print("=" * 120)
print("TEST FINISHED")
print("=" * 120)
