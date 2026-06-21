from fastapi import APIRouter
from app.api.v1.endpoints import legal

api_router = APIRouter()
api_router.include_router(legal.router, prefix="/legal", tags=["legal"])
