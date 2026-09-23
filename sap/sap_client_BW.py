# -*- coding: utf-8 -*-

import subprocess
import time

import pythoncom
import win32com.client


class SAPClient:

    def __init__(
        self,
        system_data=None
    ):

        self.system_data = (
            system_data
            if system_data
            else {}
        )

    def attach_to_sap(
        self,
        timeout=60
    ):

        pythoncom.CoInitialize()

        # Must match the SAP Logon entry text exactly
        entry = (
            self.system_data.get("sap_logon_entry")
            or "B4D - BW Razvoje"
        )

        print("👉 Starting SAP Logon...")
        print(f"   SDC: {self.system_data.get('sdc_name', 'DEFAULT')}")
        print(f"   Environment: {self.system_data.get('environment', 'DEFAULT')}")
        print(f"   SAP Logon Entry: {entry}")

        subprocess.Popen(
            [r"C:\Program Files\SAP\FrontEnd\SAPgui\saplogon.exe"]
        )

        # Wait for the scripting engine to come up
        start = time.time()
        application = None

        while application is None:

            try:

                application = (
                    win32com.client.GetObject("SAPGUI")
                    .GetScriptingEngine
                )

            except Exception as error:

                print(f"⏳ Waiting for SAP GUI Scripting... ({error})")

                if time.time() - start > timeout:

                    raise TimeoutError(
                        "SAP GUI scripting was not ready "
                        "within the timeout."
                    ) from error

                time.sleep(1)

        print("✅ Scripting engine ready")

        # Open the connection via scripting; True = wait until connected
        connection = application.OpenConnection(entry, True)

        print("✅ Connection opened")

        # Wait for the session to become visible to scripting
        session_start = time.time()
        last_count = None

        while True:

            try:

                count = connection.Children.Count

            except Exception as error:

                count = -1

                print(f"⏳ Connection not readable yet: {error}")

            if count != last_count:

                print(f"⏳ Sessions on connection: {count}")

                last_count = count

            if count > 0:

                session = connection.Children(0)

                print("✅ Login session detected")

                return session

            if time.time() - session_start > timeout:

                raise RuntimeError(
                    "Connection opened but no scriptable session "
                    "appeared. Check for a SAP GUI popup and the "
                    "scripting options in SAP Logon."
                )

            time.sleep(1)