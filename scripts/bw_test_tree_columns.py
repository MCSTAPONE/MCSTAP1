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

print()
print("=" * 80)
print("COLUMN DISCOVERY")
print("=" * 80)

try:

    columns = tree.GetColumnNames()

    print("COLUMN NAMES")
    print(columns)

except Exception as ex:

    print(
        "GetColumnNames ERROR:",
        ex
    )

try:

    titles = tree.GetColumnTitles()

    print()
    print("COLUMN TITLES")
    print(titles)

except Exception as ex:

    print(
        "GetColumnTitles ERROR:",
        ex
    )

print()
print("=" * 80)
print("TEST FINISHED")
print("=" * 80)