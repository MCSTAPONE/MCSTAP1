# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(
    str(project_root)
)

from services.bw_relationship_sync_service import (
    BWRelationshipSyncService
)

BWRelationshipSyncService.create_relationship(
    "0COSTCENTER",
    "ONIPO_COSTCENTER"
)

BWRelationshipSyncService.create_relationship(
    "0COSTCENTER",
    "ONIMO_COSTCENTER"
)

print(
    "Relationships loaded."
)