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

    print()
    print("=" * 80)
    print("OPEN RSRT")
    print("=" * 80)

    session.findById(
        "wnd[0]/tbar[0]/okcd"
    ).text = "RSRT"

    session.findById(
        "wnd[0]"
    ).sendVKey(0)

    time.sleep(2)

    #
    # Use query already proven to exist
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).text = "A31RMM03Q0005"

    print(
        "Query entered: A31RMM03Q0005"
    )

    time.sleep(1)

    print()
    print("=" * 80)
    print("OPEN TECHNICAL INFORMATION")
    print("=" * 80)

    session.findById(
        "wnd[0]/usr/cntlCONTAINER_TOOLBAR_1/shellcont/shell"
    ).pressButton(
        "TECH"
    )

    time.sleep(5)

    print()
    print("=" * 80)
    print("ACTIVE WINDOWS")
    print("=" * 80)

    try:

        print(
            "Main Window:",
            session.findById(
                "wnd[0]"
            ).Text
        )

    except Exception as ex:

        print(
            "Main Window Error:",
            ex
        )

    try:

        print(
            "Popup Window:",
            session.findById(
                "wnd[1]"
            ).Text
        )

    except Exception as ex:

        print(
            "Popup Window Error:",
            ex
        )

    print()
    print("=" * 80)
    print("WND[0] CONTROLS")
    print("=" * 80)

    obj = session.findById(
        "wnd[0]/usr"
    )

    print(
        "Children:",
        obj.Children.Count
    )

    for i in range(
        obj.Children.Count
    ):

        try:

            child = obj.Children(i)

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

    try:

        print()
        print("=" * 80)
        print("WND[1] CONTROLS")
        print("=" * 80)

        popup = session.findById(
            "wnd[1]"
        )

        print(
            "Children:",
            popup.Children.Count
        )

        for i in range(
            popup.Children.Count
        ):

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

    except Exception:

        print(
            "No popup detected."
        )

    print()
    print("=" * 80)
    print("TEST FINISHED")
    print("=" * 80)

finally:

    SAPLogoutBW.logout(
        session
    )