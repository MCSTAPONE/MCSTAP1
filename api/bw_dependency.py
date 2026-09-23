# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import RedirectResponse

from api.shared import templates

from services.bw_dependency_service import (
    BWDependencyService
)

router = APIRouter()


@router.get("/bw-dependency")
def list_objects(request: Request):

    objects = BWDependencyService.get_all()

    return templates.TemplateResponse(
        request=request,
        name="bw_dependency/list.html",
        context={
            "objects": objects
        }
    )


@router.get("/bw-dependency/create")
def create_form(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="bw_dependency/create.html",
        context={}
    )


@router.post("/bw-dependency/create")
async def create_object(request: Request):

    form = await request.form()

    BWDependencyService.create(dict(form))

    return RedirectResponse(
        "/bw-dependency",
        status_code=302
    )


@router.get("/bw-dependency/view/{object_id}")
def view_object(
    request: Request,
    object_id: int
):

    item = BWDependencyService.get_by_id(object_id)

    return templates.TemplateResponse(
        request=request,
        name="bw_dependency/view.html",
        context={
            "item": item
        }
    )