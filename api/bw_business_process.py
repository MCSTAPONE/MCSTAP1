# -*- coding: utf-8 -*-
from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import RedirectResponse

from api.shared import templates

from services.bw_business_process_service import (
    BWBusinessProcessService
)

router = APIRouter()


@router.get("/bw_business_process")
def list_processes(request: Request):

    processes = (
        BWBusinessProcessService.get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_business_process/list.html",
        context={
            "processes": processes
        }
    )


@router.get("/bw_business_process/create")
def create_form(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="bw_business_process/create.html",
        context={}
    )


@router.post("/bw_business_process/create")
async def create_process(
        request: Request
):

    form = await request.form()

    BWBusinessProcessService.create(
        dict(form)
    )

    return RedirectResponse(
        "/bw_business_process",
        status_code=302
    )