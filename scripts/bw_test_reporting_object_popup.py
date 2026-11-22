# -*- coding: utf-8 -*-

import sys
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(str(project_root))

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin
from sap.sap_logout_BW import SAPLogoutBW


TARGET_OBJECT = "A46RMM90"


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

    print()
    print("=" * 80)
    print("REPORTING OBJECT POPUP TEST")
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
    # Open Query Search
    #
    session.findById(
        "wnd[0]/usr/ctxtGENUNIID"
    ).setFocus()

    session.findById(
        "wnd[0]"
    ).sendVKey(4)

    time.sleep(2)

    #
    # Open InfoAreas
    #
    session.findById(
        "wnd[1]/usr/btnINFOAREA"
    ).press()

    time.sleep(3)

    tree = session.findById(
        "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
    )

    nodes = tree.GetAllNodeKeys()

    target_node = None

    for node in nodes:

        try:

            text = tree.GetNodeTextByKey(
                node
            )

            if text == TARGET_OBJECT:

                target_node = node

                break

        except Exception:
            pass

    print(
        "OBJECT:",
        TARGET_OBJECT
    )

    print(
        "NODE:",
        target_node
    )

    if not target_node:

        print(
            "TARGET OBJECT NOT FOUND"
        )

        raise SystemExit()

    #
    # Open object
    #
    tree.SelectNode(
        target_node
    )

    time.sleep(1)

    tree.DoubleClickNode(
        target_node
    )

    time.sleep(5)

    print()
    print(
        "WINDOW COUNT:",
        session.Children.Count
    )

    #
    # Inspect all SAP windows
    #
    print()
    print("=" * 80)
    print("WINDOW INVENTORY")
    print("=" * 80)

    for i in range(
        session.Children.Count
    ):

        try:

            wnd = session.Children(i)

            print()
            print(
                f"WINDOW {i}"
            )

            try:

                print(
                    "ID:",
                    wnd.Id
                )

            except:
                pass

            try:

                print(
                    "TEXT:",
                    wnd.Text
                )

            except:
                pass

            try:

                print(
                    "TYPE:",
                    wnd.Type
                )

            except:
                pass

            try:

                print(
                    "CHILDREN:",
                    wnd.Children.Count
                )

            except:
                pass

        except Exception as ex:

            print(
                "WINDOW ERROR:",
                ex
            )

    #
    # Inspect popup if present
    #
    if session.Children.Count > 1:

        print()
        print("=" * 80)
        print("WND[1] DETAILS")
        print("=" * 80)

        popup = session.findById(
            "wnd[1]"
        )

        try:

            print(
                "TITLE:",
                popup.Text
            )

        except Exception as ex:

            print(
                "TITLE ERROR:",
                ex
            )

        try:

            print(
                "TYPE:",
                popup.Type
            )

        except Exception as ex:

            print(
                "TYPE ERROR:",
                ex
            )

        try:

            print(
                "CHILDREN:",
                popup.Children.Count
            )

        except Exception as ex:

            print(
                "CHILDREN ERROR:",
                ex
            )

        try:

            for i in range(
                popup.Children.Count
            ):

                child = popup.Children(i)

                print()

                print(
                    "INDEX:",
                    i
                )

                try:

                    print(
                        "ID:",
                        child.Id
                    )

                except:
                    pass

                try:

                    print(
                        "TYPE:",
                        child.Type
                    )

                except:
                    pass

                try:

                    print(
                        "NAME:",
                        child.Name
                    )

                except:
                    pass

                try:

                    print(
                        "TEXT:",
                        child.Text
                    )

                except:
                    pass

        except Exception as ex:

            print(
                "POPUP INSPECTION ERROR:",
                ex
            )

    print()
    print("=" * 80)
    print("TEST FINISHED")
    print("=" * 80)

finally:

    try:

        if session.Children.Count > 1:

            try:

                session.findById(
                    "wnd[1]"
                ).close()

            except Exception:
                pass

    except Exception:
        pass

    SAPLogoutBW.logout(
        session
    )