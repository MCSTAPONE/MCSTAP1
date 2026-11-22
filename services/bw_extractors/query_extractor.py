# -*- coding: utf-8 -*-

import time


class BWQueryExtractor:

    @staticmethod
    def open_rszcompdir(
        session
    ):

        session.findById(
            "wnd[0]/tbar[0]/okcd"
        ).text = "SE16"

        session.findById(
            "wnd[0]"
        ).sendVKey(0)

        import time

        time.sleep(2)

        session.findById(
            "wnd[0]/usr/ctxtDATABROWSE-TABLENAME"
        ).text = "RSZCOMPDIR"

        session.findById(
            "wnd[0]"
        ).sendVKey(0)

        time.sleep(2)

        print(
            "RSZCOMPDIR opened successfully."
        )

    @staticmethod
    def execute_rszcompdir(
        session
    ):

        session.findById(
            "wnd[0]/usr/ctxtI2-LOW"
        ).text = "A"

        session.findById(
            "wnd[0]"
        ).sendVKey(8)

        time.sleep(3)

        print(
            "RSZCOMPDIR executed."
        )
        
        return True
        
    @staticmethod
    def extract_queries(
        session,
        start_row=5,
        end_row=50
    ):

        queries = []

        for row in range(
            start_row,
            end_row
        ):

            try:

                query_name = (
                    session.findById(
                        f"wnd[0]/usr/lbl[39,{row}]"
                    ).Text.strip()
                )

                if not query_name:

                    continue

                queries.append(
                    query_name
                )

            except Exception:

                break

        return queries