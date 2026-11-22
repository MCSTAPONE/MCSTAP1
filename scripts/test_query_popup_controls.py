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

# Open RSRT
session.findById(
    "wnd[0]/tbar[0]/okcd"
).text = "RSRT"

session.findById(
    "wnd[0]"
).sendVKey(0)

time.sleep(2)

# Put focus on query field
session.findById(
    "wnd[0]/usr/ctxtGENUNIID"
).setFocus()

# Open F4
session.findById(
    "wnd[0]"
).sendVKey(4)

time.sleep(3)

print()
print("=" * 80)
print("POPUP CONTROLS")
print("=" * 80)

popup = session.findById("wnd[1]")

print(
    "Children:",
    popup.Children.Count
)

for i in range(popup.Children.Count):

    try:

        child = popup.Children(i)

        print(
            i,
            child.Id,
            child.Type
        )

    except Exception as ex:

        print(
            "ERROR:",
            ex
        )