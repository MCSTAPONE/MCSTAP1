# -*- coding: utf-8 -*-

from database.bw_db import get_bw_connection

from services.bw_impact_analysis_service import (
    BWImpactAnalysisService
)


class BWRiskAssessmentService:

    @staticmethod
    def assess(object_id):

        result = (
            BWImpactAnalysisService
            .analyze(object_id)
        )

        dependency_count = (
            result["impact_count"]
        )

        process_count = len(
            result["affected_processes"]
        )

        risk_score = 0

        # Dependency Risk

        if dependency_count >= 3:
            risk_score += 30

        # Process Risk

        if process_count >= 2:
            risk_score += 30

        # Business Impact Risk

        if result["business_impact"] == "CRITICAL":
            risk_score += 40

        elif result["business_impact"] == "HIGH":
            risk_score += 30

        elif result["business_impact"] == "MEDIUM":
            risk_score += 20

        # Risk Level

        if risk_score >= 80:

            risk_level = "HIGH"

        elif risk_score >= 50:

            risk_level = "MEDIUM"

        else:

            risk_level = "LOW"

        # Recommendation

        if risk_level == "HIGH":

            recommendation = (
                "Full regression testing required "
                "before transport."
            )

        elif risk_level == "MEDIUM":

            recommendation = (
                "Targeted regression testing "
                "recommended."
            )

        else:

            recommendation = (
                "Standard validation is sufficient."
            )

        return {

            "risk_score": risk_score,

            "risk_level": risk_level,

            "dependency_count":
                dependency_count,

            "process_count":
                process_count,

            "recommendation":
                recommendation
        }