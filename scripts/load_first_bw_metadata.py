# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from services.bw_metadata_loader_service import (
    BWMetadataLoaderService
)

BWMetadataLoaderService.load_infoobject(
    "0COSTCENTER",
    "CHA",
    "ACT",
    "SAP",
    "BW",
    "COSTCENTER"
)

BWMetadataLoaderService.load_query(
    "ONIPO_COSTCENTER",
    "SAP",
    "",
    "SAP",
    None
)

BWMetadataLoaderService.load_process_chain(
    "AIH00011",
    "DTP_LOAD",
    "TEST"
)

print("BW metadata loaded successfully.")
