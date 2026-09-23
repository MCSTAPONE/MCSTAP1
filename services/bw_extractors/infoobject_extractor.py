# -*- coding: utf-8 -*-

import time


class BWInfoObjectExtractor:

    @staticmethod
    def open_rsdiobj(
        session
    ):

        session.findById(
            "wnd[0]/tbar[0]/okcd"
        ).text = "SE16"

        session.findById(
            "wnd[0]"
        ).sendVKey(0)

        time.sleep(2)

        session.findById(
            "wnd[0]/usr/ctxtDATABROWSE-TABLENAME"
        ).text = "RSDIOBJ"

        session.findById(
            "wnd[0]"
        ).sendVKey(0)

        time.sleep(2)

        print(
            "RSDIOBJ opened successfully."
        )

        return True
    
    @staticmethod
    def execute_rsdiobj(
        session
    ):

        session.findById(
            "wnd[0]/usr/ctxtI2-LOW"
        ).text = "A"

        session.findById(
            "wnd[0]"
        ).sendVKey(8)

        print(
            "RSDIOBJ executed."
        )

        return True
    
    @staticmethod
    def read_first_rows(
        session,
        row_count=20
    ):

        grid = session.findById(
            "wnd[0]/usr/cntlGRID1/shellcont/shell"
        )

        data = []

        for row in range(row_count):

            try:

                data.append({

                    "infoobject_name":
                        grid.GetCellValue(
                            row,
                            "IOBJNM"
                        ),

                    "object_type":
                        grid.GetCellValue(
                            row,
                            "IOBJTP"
                        ),

                    "object_status":
                        grid.GetCellValue(
                            row,
                            "OBJSTAT"
                        ),

                    "owner_name":
                        grid.GetCellValue(
                            row,
                            "OWNER"
                        ),

                    "bw_application":
                        grid.GetCellValue(
                            row,
                            "BWAPPL"
                        ),

                    "field_name":
                        grid.GetCellValue(
                            row,
                            "FIELDNM"
                        )

                })

            except Exception:

                break

        return data
    
    @staticmethod
    def extract_infoobjects(
        session,
        start_row=5,
        end_row=200
    ):

        infoobjects = []

        for row in range(
            start_row,
            end_row
        ):

            try:

                infoobject_name = (
                    session.findById(
                        f"wnd[0]/usr/lbl[3,{row}]"
                    ).Text.strip()
                )

                if not infoobject_name:

                    continue

                infoobjects.append(
                    infoobject_name
                )

            except Exception:

                break

        return infoobjects