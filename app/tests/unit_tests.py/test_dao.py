import pytest
from app.dao import find_documents, delete_document_by_id
from app.database import async_session_maker
from app.models import Document
from datetime import date


@pytest.mark.asyncio
async def test_find_documents_returns_list():
    result = await find_documents([1])
    assert isinstance(result, list)


@pytest.mark.asyncio
async def test_find_documents_correct_order():
    result = await find_documents([1, 2, 3])
    if len(result) > 1:
        assert result[0].created_date >= result[1].created_date


@pytest.mark.asyncio
async def test_find_documents_empty_ids():
    result = await find_documents([])
    assert result == []


@pytest.mark.asyncio
async def test_find_documents_nonexistent_ids():
    result = await find_documents([99999, 88888])
    assert result == []


@pytest.mark.asyncio
async def test_delete_existing_document():
    async with async_session_maker() as session:
        doc = Document(
            text="документ для удаления",
            rubrics=["VK-123"],
            created_date=date(2024, 1, 1)
        )
        session.add(doc)
        await session.commit()
        await session.refresh(doc)
        doc_id = doc.id

    result = await delete_document_by_id(doc_id)
    assert result is not None
    assert result.id == doc_id
    
    check = await find_documents([doc_id])
    assert check == []