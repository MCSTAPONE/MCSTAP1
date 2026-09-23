# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_metadata_sync_service import (
    BWMetadataSyncService
)

router = APIRouter()


@router.get(
    "/bw_metadata_sync"
)
def bw_metadata_sync(
        request: Request
):

    return templates.TemplateResponse(
        request=request,
        name="bw_metadata_sync/index.html",
        context={}
    )


@router.post(
    "/bw_metadata_sync/run"
)
def run_bw_metadata_sync(
        request: Request
):

    result = (
        BWMetadataSyncService
        .sync_infoobjects()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_metadata_sync/index.html",
        context={
            "result": result
        }
    )