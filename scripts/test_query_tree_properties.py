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

login = SAPLogin(session, system_data)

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

shell = session.findById(
    "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
)

print()
print("=" * 80)
print("SHELL INFO")
print("=" * 80)

try:
    print("Type:", shell.Type)
except:
    pass

try:
    print("SubType:", shell.SubType)
except:
    pass

try:
    print("Name:", shell.Name)
except:
    pass

try:
    print("Text:", shell.Text)
except:
    pass