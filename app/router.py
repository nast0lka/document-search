from asyncpg import DataError
from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.templating import Jinja2Templates
from app.dao import find_documents, delete_document_by_id
from app.e_search import search_elastic

templates = Jinja2Templates(directory="app/templates")

router = APIRouter(
    prefix="",
    tags=["find_text"],
)

@router.get("/", summary="Главная страница")
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "results": [],
            "query": "",
            "searched": False
        }
    )

@router.get("/search", summary="Поиск документов", description="Принимает текстовый запрос, ищет в Elasticsearch, возвращает первые 20 документов упорядоченных по дате создания")
async def search(request: Request, query: str):
    ids = await search_elastic(query)
    documents = await find_documents(ids)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "results": documents,
            "query": query,
            "searched": True
        }
    )


@router.get("/delete", summary="Страница удаления")
async def delete_document(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="delete.html",
        context={
            "message": "",
        }
    )

@router.post("/delete", summary="Удалить документ", description="Удаляет документ из PostgreSQL и Elasticsearch по ID")
async def delete_document(request: Request, id: int = Form(...)):
    try:
        document = await delete_document_by_id(id)
        message = "Документ успешно удален" if document else "Документ не найден"
    except DataError:
        message = "Некорректный ID"

    return templates.TemplateResponse(
        request=request,
        name="delete.html",
        context={
            "message": message,
        }
    )