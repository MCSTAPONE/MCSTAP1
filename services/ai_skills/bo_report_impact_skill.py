# -*- coding: utf-8 -*-

from services.ai_skills.bo_report_dependency_skill import (find_reports_using_object)

from services.ai_skills.bw_risk_skill import (assess_bw_risk)


def analyze_report_impact(
        object_name
):

    reports = (
        find_reports_using_object(
            object_name
        )
    )

    risk = (
        assess_bw_risk(
            object_name
        )
    )

    answer = (
        "REPORT IMPACT ANALYSIS\n\n"
    )

    answer += (
        f"Changed Object:\n"
        f"{object_name}\n\n"
    )

    answer += reports

    answer += "\n\n"

    answer += (
        "Business Impact:\n\n"
        "Executive Reporting "
        "may be impacted.\n\n"
    )

    answer += (
        "Recommendation:\n\n"
        "- Validate BW Query\n"
        "- Validate BO Reports\n"
        "- Validate Executive Package\n"
        "- Execute Reporting "
        "Regression Tests\n"
    )

    return answer