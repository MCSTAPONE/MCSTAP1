# -*- coding: utf-8 -*-

import time


class BWQueryRelationshipExtractor:

    @staticmethod
    def open_rsrt(
        session
    ):

        session.findById(
            "wnd[0]/tbar[0]/okcd"
        ).text = "RSRT"

        session.findById(
            "wnd[0]"
        ).sendVKey(0)

        time.sleep(3)

        print(
            "RSRT opened successfully."
        )

    @staticmethod
    def load_query(
        session,
        query_name
    ):

        session.findById(
            "wnd[0]/usr/ctxtGENUNIID"
        ).text = query_name

        session.findById(
            "wnd[0]/usr/ctxtGENUNIID"
        ).caretPosition = len(
            query_name
        )

        print(
            f"Query loaded: {query_name}"
        )

    @staticmethod
    def open_technical_information(
        session
    ):

        session.findById(
            "wnd[0]/usr/cntlCONTAINER_TOOLBAR_1/shellcont/shell"
        ).pressButton(
            "TECH"
        )

        import time

        time.sleep(5)

        print(
            "Technical Information opened."
        )

    @staticmethod
    def extract_query_relationships(
        session,
        query_name
    ):

        BWQueryRelationshipExtractor.open_rsrt(
            session
        )

        BWQueryRelationshipExtractor.load_query(
            session,
            query_name
        )

        BWQueryRelationshipExtractor.open_technical_information(
            session
        )

        return []