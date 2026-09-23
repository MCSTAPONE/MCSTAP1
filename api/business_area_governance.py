# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates
from services.business_area_governance_service import BusinessAreaGovernanceService

router = APIRouter()

service = BusinessAreaGovernanceService()


@router.get("/business-area-governance")
def business_area_governance(request: Request):

    summary = service.get_business_area_summary()

    return templates.TemplateResponse(
        request=request,
        name="business_area_governance/dashboard.html",
        context={
            "summary": summary
        }
    )