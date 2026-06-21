from unittest.mock import AsyncMock, MagicMock
import pytest
from app.services.legal_service import LegalService
from app.models.domain import LegalDocumentType
from app.schemas.legal import LegalDocumentRead, LegalDocumentUpdate

@pytest.mark.asyncio
async def test_get_document_success():
    # Mock repository
    repo = MagicMock()
    mock_doc = MagicMock()
    mock_doc.id = 1
    mock_doc.type = LegalDocumentType.PRIVACY_POLICY
    mock_doc.content = "Privacy Policy Content"
    mock_doc.version = "1.0.0"
    mock_doc.updated_at = MagicMock()
    
    repo.get_by_type = AsyncMock(return_value=mock_doc)
    
    service = LegalService(repo)
    result = await service.get_document(LegalDocumentType.PRIVACY_POLICY)
    
    assert result.content == "Privacy Policy Content"
    repo.get_by_type.assert_called_once_with(LegalDocumentType.PRIVACY_POLICY)

@pytest.mark.asyncio
async def test_update_document():
    repo = MagicMock()
    mock_doc = MagicMock()
    mock_doc.id = 1
    mock_doc.type = LegalDocumentType.TERMS_AND_CONDITIONS
    mock_doc.content = "New Terms"
    mock_doc.version = "1.1.0"
    mock_doc.updated_at = MagicMock()
    
    repo.update = AsyncMock(return_value=mock_doc)
    
    service = LegalService(repo)
    update_data = LegalDocumentUpdate(content="New Terms", version="1.1.0")
    result = await service.update_document(LegalDocumentType.TERMS_AND_CONDITIONS, update_data)
    
    assert result.content == "New Terms"
    assert result.version == "1.1.0"
    repo.update.assert_called_once_with(LegalDocumentType.TERMS_AND_CONDITIONS, update_data)
