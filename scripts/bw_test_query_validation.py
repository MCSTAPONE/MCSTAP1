# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW


QUERY_NAME = "A46RMM90"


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

try:

    login.login()

    print("=" * 80)
    print("QUERY VALIDATION")
    print("=" * 80)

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
    # Load candidate
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).text = QUERY_NAME

    print(
        f"Testing object: {QUERY_NAME}"
    )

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

    #
    # Detect screen
    #
    try:

        container = session.findById(
            "wnd[0]/usr/cntlCONTAINER_001"
        )

        print()
        print("RESULT: TECHNICAL INFORMATION OPENED")
        print("CANDIDATE VALIDATED AS QUERY")

    except Exception:

        print()
        print("RESULT: TECHNICAL INFORMATION NOT AVAILABLE")
        print("CANDIDATE NOT VALIDATED")

finally:

    SAPLogoutBW.logout(
        session
    )