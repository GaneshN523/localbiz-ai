
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import businesses, health, products, users
from app.core.config import (
    APP_NAME,
    APP_VERSION,
    STATIC_DIR,   
)


from app.core.exceptions import LocalBizException
from fastapi import FastAPI, Request, HTTPException
from app.web.routes import router as web_router


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="AI-powered local business intelligence platform",
)


# Static files
app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static",
)


# API routers
app.include_router(
    health.router,
    prefix="/api/v1",
)

app.include_router(
    users.router, 
    prefix="/api/v1",
)

app.include_router(
    businesses.router,
    prefix="/api/v1",
)


app.include_router(
    products.router,
    prefix="/api/v1",
)

# Web routes
app.include_router(web_router)


# Global application exception handler
@app.exception_handler(LocalBizException)
async def localbiz_exception_handler(
    request: Request,
    exc: LocalBizException,
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.message,
            "status_code": exc.status_code,
        },
    )

# FastAPI HTTP exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException,
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
        },
        headers=exc.headers,
    )


@app.get("/api/v1")
def api_root():
    return {
        "application": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
    }
