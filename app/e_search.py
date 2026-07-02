from elasticsearch import AsyncElasticsearch

es_client = AsyncElasticsearch(hosts="http://elasticsearch:9200")

async def create_index():
    if not await es_client.indices.exists(index="documents"):
        await es_client.indices.create(
            index="documents",
            body={
                "mappings": {
                    "properties": {
                        "id": {"type": "integer"},
                        "text": {"type": "text"}
                    }
                }
            }
        )
        print("Индекс создан")

async def search_elastic(query: str):
    try:
        result = await es_client.search(
            index="documents",
            body={"query": {"match": {"text": query}}, "size": 20}
        )
        return [hit["_source"]["id"] for hit in result["hits"]["hits"]]
    except Exception:
        return []