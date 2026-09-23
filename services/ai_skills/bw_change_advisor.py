# -*- coding: utf-8 -*-

from services.ai_skills.bw_impact_skill import (analyze_bw_impact)

from services.ai_skills.bw_dependency_skill import (show_bw_dependencies)

from services.ai_skills.bw_business_impact_skill import (show_business_impact)

from services.ai_skills.bw_risk_skill import (assess_bw_risk)


def analyze_bw_change(
        object_name
):

    impact = analyze_bw_impact(
        object_name
    )

    dependency = show_bw_dependencies(
        object_name
    )

    business = show_business_impact(
        object_name
    )

    risk = assess_bw_risk(
        object_name
    )

    answer = (
        "BW CHANGE IMPACT ADVISOR\n\n"
    )

    answer += dependency

    answer += "\n\n"

    answer += business

    answer += "\n\n"

    answer += risk

    answer += (
        "\n\n"
        "Overall Assessment:\n"
        "Change may impact downstream "
        "BW, BO and Executive Reporting "
        "objects.\n"
        "Regression testing recommended."
    )

    return answer