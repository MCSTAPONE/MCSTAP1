# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_physical_lineage_service import (
    BWPhysicalLineageService
)

from services.bw_infoobject_service import (
    BWInfoObjectService
)

router = APIRouter()


@router.get("/bw_physical_lineage")
def bw_physical_lineage(
    request: Request,
    infoobject: str = None
):

    objects = (
        BWInfoObjectService
        .get_all()
    )

    rows = []

    if infoobject:

        rows = (
            BWPhysicalLineageService
            .get_lineage(
                infoobject
            )
        )

    return templates.TemplateResponse(
        request=request,
        name="bw_physical_lineage/index.html",
        context={
            "rows": rows,
            "objects": objects,
            "infoobject": infoobject
        }
    )