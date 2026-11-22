from datetime import datetime


class BWRSRTTreeMetadataExtractor:

    def _safe_call(self, func, default=None):
        try:
            return func()
        except Exception:
            return default

    def extract_node_metadata(self, tree, node_key):

        metadata = {
            "node_key": node_key,
            "child_count": None,
            "tree_type": None,
            "icon_name": None
        }

        child_count = self._safe_call(
            lambda: tree.GetNodeChildrenCount(node_key)
        )

        if child_count is None:
            children = self._safe_call(
                lambda: tree.GetNodeChildren(node_key),
                []
            )

            if children:
                child_count = len(children)
            else:
                child_count = 0

        metadata["child_count"] = child_count

        metadata["tree_type"] = self._safe_call(
            lambda: tree.GetNodeType(node_key)
        )

        metadata["icon_name"] = self._safe_call(
            lambda: tree.GetNodeImage(node_key)
        )

        return metadata