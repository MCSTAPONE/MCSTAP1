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
# Open F4
#
session.findById(
    "wnd[0]/usr/ctxtGENUNIID"
).setFocus()

session.findById(
    "wnd[0]"
).sendVKey(4)

time.sleep(3)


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

selected_node = None
selected_text = None

for node in nodes:

    try:

        child_count = tree.GetNodeChildrenCount(
            node
        )

        if child_count == 0:

            selected_node = node

            selected_text = (
                tree.GetNodeTextByKey(node)
            )

            break

    except Exception:

        pass


print()
print("=" * 80)
print("LEAF NODE TEST")
print("=" * 80)

print(
    "Node Key :",
    selected_node
)

print(
    "Node Text:",
    selected_text
)

print()

print("Selecting node...")

tree.SelectNode(
    selected_node
)

time.sleep(1)

print("Pressing OK...")

session.findById(
    "wnd[1]/usr/btnOK"
).press()

time.sleep(2)

print()

print("=" * 80)
print("RSRT FIELD")
print("=" * 80)

try:

    value = session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).text

    print(
        "GENUNIID:",
        value
    )

except Exception as ex:

    print(
        "ERROR:",
        ex
    )

print()
print("=" * 80)
print("TEST FINISHED")
print("=" * 80)