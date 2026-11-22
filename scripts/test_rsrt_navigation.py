# -*- coding: utf-8 -*-

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sys.path.append(
    str(project_root)
)

from sap.sap_client_BW import SAPClient
from sap.sap_login_BW import SAPLogin

from services.bw_extractors.query_relationship_extractor import (
    BWQueryRelationshipExtractor
)

system_data = {

    "sap_logon_entry":
        "B4D - BW Razvoje",

    "client":
        "400",

    "language":
        "EN",

    "environment":
        "BW",

    "sdc_name":
        "BW"
}

client = SAPClient(
    system_data
)

session = client.attach_to_sap()

login = SAPLogin(
    session,
    system_data
)

login.login()

BWQueryRelationshipExtractor.extract_query_relationships(
    session,
    "A31RMM03Q0005"
)