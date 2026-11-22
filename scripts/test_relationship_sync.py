# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = (
    Path(__file__)
    .resolve()
    .parent.parent
)

sys.path.append(
    str(project_root)
)

from services.bw_extractors.query_relationship_extractor import (
    BWQueryRelationshipExtractor
)

from services.bw_extractors.query_relationship_repository_sync import (
    BWQueryRelationshipRepositorySync
)

query_name = (
    "A31RMM03Q0005"
)

infoobjects = (
    BWQueryRelationshipExtractor
    .extract_query_relationships(
        query_name
    )
)

count = (
    BWQueryRelationshipRepositorySync
    .sync(
        query_name,
        infoobjects
    )
)

print()

print(
    f"Relationships created: "
    f"{count}"
)