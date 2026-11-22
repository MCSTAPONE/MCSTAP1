# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(
    str(project_root)
)

from services.bw_reporting_object_validation_service import (
    BWReportingObjectValidationService
)

rows = (
    BWReportingObjectValidationService
    .get_reporting_objects()
)

print()
print("=" * 80)
print("REPORTING OBJECTS")
print("=" * 80)

for row in rows:

    print(
        row["object_name"]
    )

print()
print(
    f"Reporting Objects: {len(rows)}"
)
