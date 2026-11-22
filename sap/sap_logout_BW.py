# -*- coding: utf-8 -*-

import time


class SAPLogoutBW:

    @staticmethod
    def logout(
        session
    ):

        try:

            print(
                "Starting BW logout..."
            )

            #
            # Close modal popups first
            #
            while True:

                try:

                    popup = session.findById(
                        "wnd[1]"
                    )

                    print(
                        f"Closing popup: "
                        f"{popup.Text}"
                    )

                    popup.close()

                    time.sleep(1)

                except Exception:

                    break

            #
            # Return to SAP Easy Access
            #
            for _ in range(20):

                try:

                    title = (
                        session.findById(
                            "wnd[0]"
                        ).Text
                    )

                    print(
                        f"Current screen: "
                        f"{title}"
                    )

                    if (
                        "SAP Easy Access"
                        in title
                    ):
                        break

                    session.findById(
                        "wnd[0]"
                    ).sendVKey(3)

                    time.sleep(1)

                except Exception:

                    break

            #
            # Try standard logoff
            #
            try:

                session.findById(
                    "wnd[0]"
                ).sendVKey(15)

                time.sleep(1)

            except Exception as ex:

                print(
                    f"Logoff key failed: "
                    f"{ex}"
                )

            #
            # Confirmation popup
            #
            try:

                session.findById(
                    "wnd[1]/usr/btnSPOP-OPTION1"
                ).press()

                print(
                    "Logout confirmed."
                )

            except Exception:

                pass

            print(
                "BW session closed."
            )

        except Exception as error:

            print(
                f"BW Logout Warning: "
                f"{error}"
            )