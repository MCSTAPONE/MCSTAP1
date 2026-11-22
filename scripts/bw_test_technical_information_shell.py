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


try:

    #
    # RSRT
    #
    session.findById(
        "wnd[0]/tbar[0]/okcd"
    ).text = "RSRT"

    session.findById(
        "wnd[0]"
    ).sendVKey(0)

    time.sleep(2)

    #
    # Query
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).text = "A31RMM03Q0005"

    time.sleep(1)

    #
    # Technical Information
    #
    session.findById(
        "wnd[0]/usr/cntlCONTAINER_TOOLBAR_1/shellcont/shell"
    ).pressButton(
        "TECH"
    )

    time.sleep(5)

    shell = session.findById(
        "wnd[0]/usr/cntlCONTAINER_001/shellcont/shell"
    )

    print()
    print("=" * 80)
    print("TECHNICAL INFORMATION SHELL")
    print("=" * 80)

    print(
        "Type    :",
        shell.Type
    )

    print(
        "SubType :",
        shell.SubType
    )

    print(
        "Text    :",
        shell.Text
    )

    print()

    print("=" * 80)
    print("AVAILABLE METHODS")
    print("=" * 80)

    for item in sorted(
        dir(shell)
    ):
        print(item)

    print()
    print("=" * 80)
    print("TEST FINISHED")
    print("=" * 80)

finally:

    SAPLogoutBW.logout(
        session
    )