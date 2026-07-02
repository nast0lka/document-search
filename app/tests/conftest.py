import asyncio
import json

import pytest
from app.database import engine, Base
from app.config import settings
from app.models import Document
from app.database import async_session_maker
from datetime import date


@pytest.fixture(autouse=True, scope="session")
async def prepare_database():
    assert settings.MODE == "TEST"
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    def open_mock_file():
        with open("app/tests/test_data.json", encoding="utf-8") as f:
            return json.load(f)
    
    async with async_session_maker() as session:
        data = open_mock_file()
        for doc in data:
            document = Document(
                text=doc["text"],
                rubrics=doc["rubrics"],
                created_date=date.fromisoformat(doc["created_date"])
            )
            session.add(document)
        await session.commit()

