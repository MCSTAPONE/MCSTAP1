# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_risk_assessment_service import (
    BWRiskAssessmentService
)

router = APIRouter()


@router.get("/bw_risk_assessment")
def bw_risk_assessment(
        request: Request,
        object_id: int = None
):

    objects = (
        BWRiskAssessmentService
        .get_objects()
    )

    assessment = None

    if object_id:

        assessment = (
            BWRiskAssessmentService
            .assess(object_id)
        )

    return templates.TemplateResponse(
        request=request,
        name="bw_risk_assessment/analysis.html",
        context={
            "objects": objects,
            "assessment": assessment
        }
    )