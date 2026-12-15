from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates


PAGE_MEDIA_TYPE = "application/vnd.mcstap.page+json"


class PageTemplates(Jinja2Templates):
    """Negotiate page data for Next.js while retaining direct browser access."""

    def TemplateResponse(self, request, name, context, **kwargs):
        if request.headers.get("accept") == PAGE_MEDIA_TYPE:
            return JSONResponse(
                jsonable_encoder(context),
                media_type=PAGE_MEDIA_TYPE,
                headers={"Cache-Control": "private, no-store", "Vary": "Accept"},
            )
        response = super().TemplateResponse(
            request=request, name=name, context=context, **kwargs
        )
        response.headers.add_vary_header("Accept")
        return response


templates = PageTemplates(directory="templates")
