from pydantic import BaseModel, ConfigDict
from datetime import datetime
from app.models.domain import LegalDocumentType

class LegalDocumentBase(BaseModel):
    content: str
    version: str = "1.0.0"

class LegalDocumentUpdate(BaseModel):
    content: str | None = None
    version: str | None = None

class LegalDocumentRead(LegalDocumentBase):
    id: int
    type: LegalDocumentType
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
