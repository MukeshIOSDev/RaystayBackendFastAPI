from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.repositories.legal_repository import LegalRepository
from app.services.legal_service import LegalService
from app.schemas.legal import LegalDocumentRead, LegalDocumentUpdate
from app.models.domain import LegalDocumentType

router = APIRouter()

def get_legal_service(db: AsyncSession = Depends(get_db)) -> LegalService:
    repository = LegalRepository(db)
    return LegalService(repository)

@router.get("/privacy-policy", response_model=LegalDocumentRead)
async def get_privacy_policy(
    service: LegalService = Depends(get_legal_service),
):
    return await service.get_document(LegalDocumentType.PRIVACY_POLICY)

@router.patch("/privacy-policy", response_model=LegalDocumentRead)
async def update_privacy_policy(
    obj_in: LegalDocumentUpdate,
    service: LegalService = Depends(get_legal_service),
):
    # TODO: Add Admin-only check once Auth is implemented in Phase 2
    return await service.update_document(LegalDocumentType.PRIVACY_POLICY, obj_in)

@router.get("/terms-and-conditions", response_model=LegalDocumentRead)
async def get_terms_and_conditions(
    service: LegalService = Depends(get_legal_service),
):
    return await service.get_document(LegalDocumentType.TERMS_AND_CONDITIONS)

@router.patch("/terms-and-conditions", response_model=LegalDocumentRead)
async def update_terms_and_conditions(
    obj_in: LegalDocumentUpdate,
    service: LegalService = Depends(get_legal_service),
):
    # TODO: Add Admin-only check once Auth is implemented in Phase 2
    return await service.update_document(LegalDocumentType.TERMS_AND_CONDITIONS, obj_in)
