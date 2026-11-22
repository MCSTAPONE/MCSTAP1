# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_repository_explorer_service import (
    BWRepositoryExplorerService
)

router = APIRouter()


@router.get("/bw_repository_explorer")
def bw_repository_explorer(
    request: Request
):

    rows = (
        BWRepositoryExplorerService
        .get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_repository_explorer/index.html",
        context={
            "rows": rows
        }
    )