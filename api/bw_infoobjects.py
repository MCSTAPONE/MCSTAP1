# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_infoobject_service import (
    BWInfoObjectService
)

router = APIRouter()


@router.get(
    "/bw_infoobjects"
)
def bw_infoobjects(
    request: Request
):

    rows = (
        BWInfoObjectService
        .get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_infoobjects/index.html",
        context={
            "rows": rows
        }
    )