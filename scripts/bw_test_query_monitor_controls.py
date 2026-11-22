# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path


project_root = Path(__file__).resolve().parent.parent

sys.path.append(
    str(project_root)
)

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW


def dump_controls(
    obj,
    level=0
):

    prefix = " " * (level * 2)

    try:

        print(
            prefix,
            obj.Id,
            "|",
            obj.Type
        )

    except Exception:
        pass

    try:

        for i in range(
            obj.Children.Count
        ):

            dump_controls(
                obj.Children(i),
                level + 1
            )

    except Exception:
        pass


system_data = {

    "sap_logon_entry":
        "B4D - BW Razvoje",

    "client":
        "400",

    "language":
        "EN",

    "environment":
        "BW",

    "sdc_name":
        "BW"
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
print(
    "Opening RSRT..."
)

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
print(
    "Opening F4 Help..."
)

session.findById(
    "wnd[0]/usr/ctxtGENUNIID"
).setFocus()

session.findById(
    "wnd[0]"
).sendVKey(4)

time.sleep(3)


print()
print("=" * 80)
print("MANUAL STEP")
print("=" * 80)
print(
    "1. Press INFOAREA"
)
print(
    "2. Navigate to A46RMM90"
)
print(
    "3. Select A46RMM90"
)
print(
    "4. Press OK"
)
print(
    "5. Wait until Query Monitor is visible"
)
print()

input(
    "Press ENTER when Query Monitor is visible..."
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
        "ERROR:",
        ex
    )


print()
print("=" * 80)
print("WINDOW DUMP")
print("=" * 80)

try:

    dump_controls(
        session.findById(
            "wnd[0]"
        )
    )

except Exception as ex:

    print(
        "WINDOW DUMP ERROR:",
        ex
    )


print()
print("=" * 80)
print("TEST FINISHED")
print("=" * 80)

SAPLogoutBW.logout(
    session
)
