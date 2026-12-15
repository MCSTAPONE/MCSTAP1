# -*- coding: utf-8 -*-

from fastapi import APIRouter
from fastapi import Request

from api.shared import templates

from services.bw_dependency_explorer_service import (
    BWDependencyExplorerService
)

router = APIRouter()


@router.get("/bw_dependency_explorer")
def explorer(
    request: Request,
    object_id: int = None
):

    objects = (
        BWDependencyExplorerService
        .get_objects()
    )

    relationships = []

    if object_id:

        relationships = (
            BWDependencyExplorerService
            .get_relationships(object_id)
        )

    return templates.TemplateResponse(
        request=request,
        name="bw_dependency_explorer/explorer.html",
        context={
            "objects": objects,
            "selected_object_id": object_id,
            "relationships": relationships,
            "selected_object": object_id
        }
    )