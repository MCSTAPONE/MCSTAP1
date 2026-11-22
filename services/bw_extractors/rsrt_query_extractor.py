# -*- coding: utf-8 -*-

import time


class RSRTQueryExtractor:

    @staticmethod
    def open_rsrt(
        session
    ):

        print()
        print("=" * 80)
        print("OPEN RSRT")
        print("=" * 80)

        session.findById(
            "wnd[0]/tbar[0]/okcd"
        ).text = "/nRSRT"

        session.findById(
            "wnd[0]"
        ).sendVKey(0)

        time.sleep(3)

        try:

            print(
                "Current screen:",
                session.findById(
                    "wnd[0]"
                ).Text
            )

        except Exception as ex:

            print(
                "Screen detection failed:",
                ex
            )

    @staticmethod
    def open_infoareas(
        session
    ):

        print()

        try:

            print(
                "Current screen before INFOAREA:",
                session.findById(
                    "wnd[0]"
                ).Text
            )

        except Exception as ex:

            print(
                "Screen detection failed:",
                ex
            )

        session.findById(
            "wnd[0]/usr/ctxtGENUNIID"
        ).setFocus()

        session.findById(
            "wnd[0]"
        ).sendVKey(4)

        time.sleep(2)

        session.findById(
            "wnd[1]/usr/btnINFOAREA"
        ).press()

        time.sleep(3)

    @staticmethod
    def discover_nodes(
        session
    ):

        tree = session.findById(
            "wnd[1]/usr/cntlTREE_CONTAINER/shellcont/shell"
        )

        nodes = tree.GetAllNodeKeys()

        results = []

        for node in nodes:

            try:

                text = tree.GetNodeTextByKey(
                    node
                )

                try:

                    child_count = (
                        tree.GetNodeChildrenCount(
                            node
                        )
                    )

                except Exception:

                    child_count = None

                try:

                    hierarchy_level = (
                        tree.GetHierarchyLevel(
                            node
                        )
                    )

                except Exception:

                    hierarchy_level = None

                if (
                    child_count is not None
                    and child_count > 0
                ):

                    classification = (
                        "PARENT_NODE"
                    )

                    query_candidate = False

                else:

                    classification = (
                        "LEAF_NODE"
                    )

                    query_candidate = True

                results.append({

                    "node_key":
                        node,

                    "object_name":
                        text,

                    "child_count":
                        child_count,

                    "hierarchy_level":
                        hierarchy_level,

                    "classification":
                        classification,

                    "query_candidate":
                        query_candidate

                })

            except Exception:

                pass

        return results