# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates
from services.coverage_matrix_service import CoverageMatrixService

router = APIRouter()

service = CoverageMatrixService()


@router.get("/coverage-matrix")
def coverage_matrix(request: Request):

    summary = service.get_coverage_summary()
    plan_coverage = service.get_plan_coverage()       
    strategy_coverage = service.get_strategy_coverage()     
    risk_coverage = service.get_risk_coverage()
    readiness = service.get_release_readiness()
    risk_heatmap = service.get_risk_heatmap()

    return templates.TemplateResponse(
        request=request,
        name="coverage_matrix/dashboard.html",
        context={
            "summary": summary,
            "plan_coverage": plan_coverage,
			"strategy_coverage": strategy_coverage,
            "risk_coverage": risk_coverage,
            "readiness": readiness,
            "risk_heatmap": risk_heatmap
        }
    )
    
    