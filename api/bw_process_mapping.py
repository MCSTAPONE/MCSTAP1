# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import RedirectResponse

from api.shared import templates

from services.bw_process_mapping_service import (
    BWProcessMappingService
)

router = APIRouter()


@router.get("/bw_process_mapping")
def list_mappings(request: Request):

    mappings = (
        BWProcessMappingService.get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_process_mapping/list.html",
        context={
            "mappings": mappings
        }
    )


@router.get("/bw_process_mapping/create")
def create_form(request: Request):

    objects = (
        BWProcessMappingService.get_objects()
    )

    processes = (
        BWProcessMappingService.get_processes()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_process_mapping/create.html",
        context={
            "objects": objects,
            "processes": processes
        }
    )


@router.post("/bw_process_mapping/create")
async def create_mapping(request: Request):

    form = await request.form()

    BWProcessMappingService.create(
        dict(form)
    )

    return RedirectResponse(
        "/bw_process_mapping",
        status_code=302
    )