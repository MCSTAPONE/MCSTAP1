# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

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


client = SAPClient(
    system_data
)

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


test_nodes = [

    "X000392",  # Podravka - Finance

    "X000393",  # General Ledger Accounting

    "X000395",  # RDG - Total PnL

    "X000217"   # A46RMM90

]


print()
print("=" * 80)
print("NODE METADATA")
print("=" * 80)


for node in test_nodes:

    print()
    print("-" * 80)

    try:

        print(
            "NODE:",
            node
        )

        print(
            "TEXT:",
            tree.GetNodeTextByKey(
                node
            )
        )

    except Exception as ex:

        print(
            "TEXT ERROR:",
            ex
        )

    try:

        print(
            "CHILDREN:",
            tree.GetNodeChildrenCount(
                node
            )
        )

    except Exception as ex:

        print(
            "CHILDREN ERROR:",
            ex
        )

    try:

        print(
            "IMAGE:",
            tree.GetNodeImage(
                node
            )
        )

    except Exception as ex:

        print(
            "IMAGE ERROR:",
            ex
        )

    try:

        print(
            "EXPANDED:",
            tree.IsFolderExpanded(
                node
            )
        )

    except Exception as ex:

        print(
            "EXPANDED ERROR:",
            ex
        )
        
try:

    session.findById(
        "wnd[1]"
    ).close()

except:

    pass

SAPLogoutBW.logout(
    session
) 
