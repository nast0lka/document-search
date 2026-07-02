from sqlalchemy import select

from app.database import async_session_maker
from app.models import Document
from app.e_search import es_client


async def find_documents(ids: list[int]):
    async with async_session_maker() as session:
        result = await session.execute(
            select(Document).where(Document.id.in_(ids))
            .order_by(Document.created_date.desc())
        )
        documents = result.scalars().all()
    return documents

async def delete_document_by_id(id: int):
    async with async_session_maker() as session:
        result = await session.execute(
            select(Document).where(Document.id == id)
        )
        document = result.scalar()
        if document:
            await session.delete(document)
            await session.commit()
            try:
                await es_client.options(ignore_status=404).delete(
                    index="documents", 
                    id=id
                )
            except Exception:
                pass
    return document
