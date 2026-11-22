# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_relationships_service import (
    BWRelationshipService
)

router = APIRouter()


@router.get(
    "/bw_relationships"
)
def bw_relationships(
    request: Request
):

    rows = (
        BWRelationshipService
        .get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_relationships/index.html",
        context={
            "rows": rows
        }
    )