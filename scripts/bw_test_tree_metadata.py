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

print()
print("=" * 80)
print("TREE OBJECT")
print("=" * 80)

print("Type    :", tree.Type)
print("SubType :", tree.SubType)
print("Text    :", tree.Text)

print()

nodes = tree.GetAllNodeKeys()

print("=" * 80)
print("NODE COUNT")
print("=" * 80)

print(
    "Node Count:",
    len(nodes)
)

if len(nodes) == 0:

    print("No nodes found")
    sys.exit(0)


first_node = nodes[0]

print()
print("=" * 80)
print("FIRST NODE")
print("=" * 80)

print(
    "Node Key:",
    first_node
)

try:

    print(
        "Node Text:",
        tree.GetNodeTextByKey(first_node)
    )

except Exception as ex:

    print(
        "Node Text Error:",
        ex
    )


print()
print("=" * 80)
print("AVAILABLE TREE MEMBERS")
print("=" * 80)

members = dir(tree)

for member in sorted(members):

    try:

        print(member)

    except Exception:

        pass

print()
print("=" * 80)
print("TEST FINISHED")
print("=" * 80)