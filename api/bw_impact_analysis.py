# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_impact_analysis_service import (
    BWImpactAnalysisService
)

router = APIRouter()


@router.get("/bw_impact_analysis")
def impact_analysis(
        request: Request,
        object_id: int = None
):

    objects = (
        BWImpactAnalysisService.get_objects()
    )

    analysis = None

    if object_id:

        analysis = (
            BWImpactAnalysisService
            .analyze(object_id)
        )

    return templates.TemplateResponse(
        request=request,
        name="bw_impact_analysis/analysis.html",
        context={
            "objects": objects,
            "selected_object_id": object_id,
            "analysis": analysis
        }
    )