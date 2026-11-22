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
            f"{prefix}{obj.Id} | {obj.Type}"
        )
    except Exception:
        pass

    try:

        children_count = (
            obj.Children.Count
        )

        for i in range(
            children_count
        ):

            try:

                child = obj.Children(i)

                dump_controls(
                    child,
                    level + 1
                )

            except Exception:
                pass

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

    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).text = "A31RMM03Q0005"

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
    print("ACTIVE SCREEN")
    print("=" * 80)

    print(
        session.findById(
            "wnd[0]"
        ).Text
    )

    print()
    print("=" * 80)
    print("CONTROL TREE")
    print("=" * 80)

    root = session.findById(
        "wnd[0]"
    )

    dump_controls(
        root
    )

    print()
    print("=" * 80)
    print("CONTAINER_001 DETAILS")
    print("=" * 80)

    try:

        container = session.findById(
            "wnd[0]/usr/cntlCONTAINER_001"
        )

        print(
            "ID:",
            container.Id
        )

        print(
            "TYPE:",
            container.Type
        )

        try:

            print(
                "CHILDREN:",
                container.Children.Count
            )
        except Exception as ex:

            print(
                "CHILDREN ERROR:",
                ex
            )

        dump_controls(
            container
        )

    except Exception as ex:

        print(
            "CONTAINER ERROR:",
            ex
        )

    print()
    print("=" * 80)
    print("TEST FINISHED")
    print("=" * 80)

finally:

    SAPLogoutBW.logout(
        session
    )