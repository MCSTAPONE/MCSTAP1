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


print("Opening RSRT...")

session.findById(
    "wnd[0]/tbar[0]/okcd"
).text = "RSRT"

session.findById(
    "wnd[0]"
).sendVKey(0)

time.sleep(2)


print("Opening F4 Help...")

session.findById(
    "wnd[0]/usr/ctxtGENUNIID"
).setFocus()

session.findById(
    "wnd[0]"
).sendVKey(4)

time.sleep(3)


print()
print("=" * 80)
print("MANUAL ACTION REQUIRED")
print("=" * 80)
print()
print("1. Press INFOAREA")
print("2. Navigate to A46RMM90")
print("3. Select the object manually")
print("4. Press OK manually")
print("5. Wait until you return to RSRT")
print()
print("=" * 80)
print()

input(
    "Press ENTER after the RSRT screen is visible..."
)

print()
print("=" * 80)
print("RSRT FIELD CHECK")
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
print("CURRENT SCREEN")
print("=" * 80)

try:

    print(
        session.ActiveWindow.Text
    )

except Exception as ex:

    print(
        "SCREEN ERROR:",
        ex
    )

print()
print("=" * 80)
print("TEST FINISHED")
print("=" * 80)