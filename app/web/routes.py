
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.config import TEMPLATES_DIR
from app.core.dependencies import get_business_service
from app.services.business_service import BusinessService


router = APIRouter()

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


@router.get("/", response_class=HTMLResponse, name="dashboard")
def dashboard(
    request: Request,
    service: BusinessService = Depends(get_business_service),
):
    businesses = service.get_businesses()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "application_name": "LocalBiz AI",
            "page_title": "Dashboard",
            "business_count": service.get_business_count(),
            "businesses": businesses,
        },
    )


@router.get(
    "/web/summary",
    response_class=HTMLResponse,
    name="dashboard_summary",
)
def dashboard_summary(
    request: Request,
    service: BusinessService = Depends(get_business_service),
):
    return templates.TemplateResponse(
        request=request,
        name="_summary.html",
        context={
            "business_count": service.get_business_count(),
            "businesses": service.get_businesses(),
        },
    )
