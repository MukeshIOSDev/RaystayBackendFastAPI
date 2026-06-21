from app.repositories.legal_repository import LegalRepository
from app.models.domain import LegalDocumentType
from app.schemas.legal import LegalDocumentUpdate, LegalDocumentRead
from fastapi import HTTPException, status

class LegalService:
    def __init__(self, repository: LegalRepository):
        self.repository = repository

    async def get_document(self, doc_type: LegalDocumentType) -> LegalDocumentRead:
        doc = await self.repository.get_by_type(doc_type)
        if not doc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{doc_type.value.replace('_', ' ').capitalize()} not found",
            )
        return LegalDocumentRead.model_validate(doc)

    async def update_document(
        self, doc_type: LegalDocumentType, obj_in: LegalDocumentUpdate
    ) -> LegalDocumentRead:
        doc = await self.repository.update(doc_type, obj_in)
        return LegalDocumentRead.model_validate(doc)
