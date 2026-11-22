# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(
    str(project_root)
)

from services.bw_query_relationship_service import (
    BWQueryRelationshipService
)

rows = (
    BWQueryRelationshipService
    .get_queries_for_infoobject(
        "0COSTCENTER"
    )
)

for row in rows:

    print()

    print(
        row["infoobject_name"]
    )

    print(
        row["relationship_type"]
    )

    print(
        row["query_name"]
    )