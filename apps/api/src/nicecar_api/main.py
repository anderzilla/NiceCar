from typing import Annotated, Literal

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel

from nicecar_api.config import settings

SurfaceName = Literal["public", "consumer", "provider", "internal"]


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    version: str
    environment: str


class SurfaceStatusResponse(BaseModel):
    surface: SurfaceName
    ready: bool
    note: str


def require_internal_audience(
    x_nicecar_audience: Annotated[str | None, Header()] = None,
) -> None:
    """Barreira mínima de scaffold para reforçar isolamento da superfície interna.

    Na Fase 1 será substituída por validação OIDC/JWT + MFA corporativo.
    """
    if x_nicecar_audience != "nicecar:internal":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso restrito ao console interno CodeMatrix.",
        )


public_router = APIRouter(prefix="/api/v1/public", tags=["public"])
consumer_router = APIRouter(prefix="/api/v1/consumer", tags=["consumer"])
provider_router = APIRouter(prefix="/api/v1/provider", tags=["provider"])
internal_router = APIRouter(
    prefix="/api/v1/internal",
    tags=["internal"],
    dependencies=[Depends(require_internal_audience)],
)


@public_router.get("/status", response_model=SurfaceStatusResponse)
def public_status() -> SurfaceStatusResponse:
    return SurfaceStatusResponse(
        surface="public",
        ready=True,
        note="Scaffold público ativo. Nenhuma regra de negócio implementada.",
    )


@consumer_router.get("/status", response_model=SurfaceStatusResponse)
def consumer_status() -> SurfaceStatusResponse:
    return SurfaceStatusResponse(
        surface="consumer",
        ready=True,
        note="Scaffold consumidor ativo. Identidade global será implementada na Fase 1/5.",
    )


@provider_router.get("/status", response_model=SurfaceStatusResponse)
def provider_status() -> SurfaceStatusResponse:
    return SurfaceStatusResponse(
        surface="provider",
        ready=True,
        note="Scaffold prestador ativo. Multi-tenancy/RBAC/entitlements entram na Fase 1.",
    )


@internal_router.get("/status", response_model=SurfaceStatusResponse)
def internal_status() -> SurfaceStatusResponse:
    return SurfaceStatusResponse(
        surface="internal",
        ready=True,
        note="Scaffold interno CodeMatrix isolado. Requererá SSO/MFA corporativo na Fase 1.",
    )


def create_app() -> FastAPI:
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "API central compartilhada da plataforma Nice Car com fronteiras "
            "segregadas por superfície (public, consumer, provider, internal)."
        ),
    )

    @application.get("/health", response_model=HealthResponse, tags=["health"])
    def health() -> HealthResponse:
        return HealthResponse(
            status="ok",
            service="nicecar-api",
            version=settings.app_version,
            environment=settings.env,
        )

    application.include_router(public_router)
    application.include_router(consumer_router)
    application.include_router(provider_router)
    application.include_router(internal_router)
    return application


app = create_app()
