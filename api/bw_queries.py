# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_query_service import (
    BWQueryService
)

router = APIRouter()


@router.get(
    "/bw_queries"
)
def bw_queries(
    request: Request
):

    rows = (
        BWQueryService
        .get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_queries/index.html",
        context={
            "rows": rows
        }
    )