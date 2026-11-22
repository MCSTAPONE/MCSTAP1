# -*- coding: utf-8 -*-

import sys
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

print()
print("ROOT CONTROLS")
print("=" * 60)

usr = session.findById(
    "wnd[0]/usr"
)

for i in range(
    usr.Children.Count
):
    try:

        child = usr.Children(i)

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