# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import RedirectResponse

from api.shared import templates

from services.bw_relationship_service import (BWRelationshipService)

router = APIRouter()


@router.get("/bw_relationship")
def list_relationships(request: Request):

    relationships = (
        BWRelationshipService.get_all()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_relationship/list.html",
        context={
            "relationships": relationships
        }
    )


@router.get("/bw_relationship/create")
def create_form(request: Request):

    objects = (
        BWRelationshipService.get_objects()
    )

    return templates.TemplateResponse(
        request=request,
        name="bw_relationship/create.html",
        context={
            "objects": objects
        }
    )


@router.post("/bw_relationship/create")
async def create_relationship(
    request: Request
):

    form = await request.form()

    BWRelationshipService.create(
        dict(form)
    )

    return RedirectResponse(
        "/bw_relationship",
        status_code=302
    )
    
@router.get("/bw_relationship/delete/{relationship_id}")
def delete_relationship(
    relationship_id: int
):

    BWRelationshipService.delete(
        relationship_id
    )

    return RedirectResponse(
        "/bw_relationship",
        status_code=302
    )