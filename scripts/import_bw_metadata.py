# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from services.bw_bulk_metadata_import_service import (
    BWBulkMetadataImportService
)


infoobjects = (
    BWBulkMetadataImportService
    .import_infoobjects()
)

queries = (
    BWBulkMetadataImportService
    .import_queries()
)

chains = (
    BWBulkMetadataImportService
    .import_process_chains()
)

print(
    f"InfoObjects imported: {infoobjects}"
)

print(
    f"Queries imported: {queries}"
)

print(
    f"Process Chains imported: {chains}"
)