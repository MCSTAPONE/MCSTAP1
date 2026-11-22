class BWRSRTQueryClassifier:

    def classify(
        self,
        child_count,
        tree_type=None,
        icon_name=None
    ):

        if child_count is None:
            return "UNKNOWN", False

        if child_count > 0:
            return "FOLDER", False

        return "QUERY_CANDIDATE", True