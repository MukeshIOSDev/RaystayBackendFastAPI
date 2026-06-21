import enum
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, Enum
from app.db.base_class import Base

class LegalDocumentType(str, enum.Enum):
    PRIVACY_POLICY = "privacy_policy"
    TERMS_AND_CONDITIONS = "terms_and_conditions"

class LegalDocument(Base):
    __tablename__ = "legal_documents"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    type: Mapped[LegalDocumentType] = mapped_column(
        Enum(LegalDocumentType), unique=True, index=True
    )
    content: Mapped[str] = mapped_column(Text)
    version: Mapped[str] = mapped_column(default="1.0.0")

# class User(Base):
#     __tablename__ = "users"
# 
#     id: Mapped[int] = mapped_column(primary_key=True, index=True)
#     email: Mapped[str] = mapped_column(unique=True, index=True, nullable=False)
#     hashed_password: Mapped[str] = mapped_column(nullable=False)
#     full_name: Mapped[str | None] = mapped_column(nullable=True)
#     is_active: Mapped[bool] = mapped_column(default=True)
#     is_superuser: Mapped[bool] = mapped_column(default=False)
