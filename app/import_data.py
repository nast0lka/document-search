import ast
import asyncio
import pandas as pd
from datetime import datetime

from sqlalchemy import text
from app.database import Base, async_session_maker, engine
from app.models import Document
from app.e_search import es_client
from app.e_search import create_index

async def import_csv(path: str):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session_maker() as session:
        await session.execute(text("TRUNCATE TABLE documents RESTART IDENTITY"))
        await session.commit()

    await create_index()
    df = pd.read_csv(path)
    df["rubrics"] = df["rubrics"].apply(ast.literal_eval)

    async with async_session_maker() as session:
        for _, row in df.iterrows():
            doc = Document(
                text=row["text"],
                rubrics=row["rubrics"],
                created_date=datetime.fromisoformat(row["created_date"])
            )
            session.add(doc)
            await session.flush()

            await es_client.index(
                index="documents",
                id=doc.id,
                body={
                    "id": doc.id,
                    "text": doc.text
                }
            )

        await session.commit()
        print(f"Импортировано {len(df)} документов")

async def main():
    try:
        await import_csv("app/posts.csv")
    finally:
        await es_client.close()

if __name__ == "__main__":
    asyncio.run(main())
    