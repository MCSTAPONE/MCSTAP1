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

time.sleep(2)

session.findById(
    "wnd[1]/usr/btnINFOAREA"
).press()

time.sleep(3)

tree = session.findById(
    "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
)

nodes = tree.GetAllNodeKeys()

print()
print("=" * 80)
print("NODE STRUCTURE")
print("=" * 80)

for node in nodes[:25]:

    print()
    print("NODE:", node)

    try:
        print(
            "TEXT:",
            tree.GetNodeTextByKey(node)
        )
    except:
        pass

    try:
        print(
            "CHILDREN:",
            tree.GetNodeChildrenCount(node)
        )
    except:
        pass

    try:
        print(
            "EXPANDED:",
            tree.IsFolderExpanded(node)
        )
    except:
        pass