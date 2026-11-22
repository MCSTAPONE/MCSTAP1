from datetime import datetime

from services.bw_extractors.bw_rsrt_query_classifier import (
    BWRSRTQueryClassifier
)


class BWRSRTQueryClassifierSync:

    def __init__(self, repository):
        self.repository = repository
        self.classifier = BWRSRTQueryClassifier()

    def classify_record(self, record):

        classification, query_candidate = (
            self.classifier.classify(
                child_count=record["child_count"],
                tree_type=record.get("tree_type"),
                icon_name=record.get("icon_name")
            )
        )

        self.repository.update_classification(
            node_key=record["node_key"],
            child_count=record["child_count"],
            tree_type=record.get("tree_type"),
            icon_name=record.get("icon_name"),
            classification=classification,
            query_candidate=query_candidate,
            last_classified_at=datetime.utcnow()
        )