from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.domain import LegalDocument, LegalDocumentType
from app.schemas.legal import LegalDocumentUpdate

class LegalRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_type(self, doc_type: LegalDocumentType) -> LegalDocument | None:
        result = await self.db.execute(
            select(LegalDocument).filter(LegalDocument.type == doc_type)
        )
        return result.scalars().first()

    async def update(
        self, doc_type: LegalDocumentType, obj_in: LegalDocumentUpdate
    ) -> LegalDocument:
        db_obj = await self.get_by_type(doc_type)
        if not db_obj:
            # Create if not exists for simplicity in this module
            db_obj = LegalDocument(type=doc_type, content=obj_in.content or "", version=obj_in.version or "1.0.0")
            self.db.add(db_obj)
        else:
            update_data = obj_in.model_dump(exclude_unset=True)
            for field in update_data:
                setattr(db_obj, field, update_data[field])
        
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj
