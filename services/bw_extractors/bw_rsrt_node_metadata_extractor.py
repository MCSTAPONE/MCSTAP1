# -*- coding: utf-8 -*-


class BWRSRTNodeMetadataExtractor:

    @staticmethod
    def extract(
        tree,
        node_key
    ):

        child_count = None
        hierarchy_level = None

        try:

            child_count = (
                tree.GetNodeChildrenCount(
                    node_key
                )
            )

        except Exception:

            child_count = None

        try:

            hierarchy_level = (
                tree.GetHierarchyLevel(
                    node_key
                )
            )

        except Exception:

            hierarchy_level = None

        classification = (
            "PARENT_NODE"
            if (
                child_count is not None
                and child_count > 0
            )
            else
            "LEAF_NODE"
        )

        query_candidate = (
            child_count == 0
        )

        return {
            "child_count": child_count,
            "hierarchy_level": hierarchy_level,
            "classification": classification,
            "query_candidate": query_candidate
        }