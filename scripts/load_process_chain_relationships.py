# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(
    str(project_root)
)

from services.bw_process_chain_relationship_service import (
    BWProcessChainRelationshipService
)

BWProcessChainRelationshipService.create_relationship(
    "ONIMO_COSTCENTER",
    "AIH00005"
)

BWProcessChainRelationshipService.create_relationship(
    "ONIPO_COSTCENTER",
    "AIH00011"
)

print(
    "Process chain relationships loaded."
)