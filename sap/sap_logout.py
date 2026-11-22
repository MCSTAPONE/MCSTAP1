# -*- coding: utf-8 -*-

import time


class SAPLogout:

    @staticmethod
    def logout(
        session
    ):

        try:

            print(
                "Starting SAP logout..."
            )

            #
            # Go back to SAP Easy Access
            #

            for _ in range(10):

                try:

                    title = (
                        session.findById(
                            "wnd[0]"
                        ).Text
                    )

                    if (
                        "SAP Easy Access"
                        in title
                    ):
                        break

                    session.findById(
                        "wnd[0]"
                    ).sendVKey(3)

                    time.sleep(0.5)

                except Exception:
                    pass

            #
            # Logoff
            #

            session.findById(
                "wnd[0]"
            ).sendVKey(15)

            time.sleep(1)

            #
            # Confirmation Popup
            #

            try:

                session.findById(
                    "wnd[1]/usr/btnSPOP-OPTION1"
                ).press()

                print(
                    "Logout confirmed."
                )

            except Exception:

                print(
                    "No confirmation popup."
                )

            time.sleep(1)

            print(
                "BW session closed."
            )

        except Exception as error:

            print(
                f"BW Logout Warning: "
                f"{error}"
            )