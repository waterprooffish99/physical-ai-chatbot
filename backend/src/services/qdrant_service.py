from qdrant_client import QdrantClient, models

from ..config import settings

class QdrantService:
    def __init__(self, collection_name: str):
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
        )
        self.collection_name = collection_name
        self.vector_size = 1536  # for text-embedding-ada-002

    def create_collection_if_not_exists(self):
        try:
            self.client.get_collection(collection_name=self.collection_name)
        except Exception:
            self.client.recreate_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=self.vector_size, distance=models.Distance.COSINE),
            )

    def add_points(self, points: list[models.PointStruct]):
        self.create_collection_if_not_exists()
        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
            wait=True,
        )

    def search(self, vector: list[float], limit: int = 5) -> list[models.ScoredPoint]:
        self.create_collection_if_not_exists()
        return self.client.search(
            collection_name=self.collection_name,
            query_vector=vector,
            limit=limit,
        )

qdrant_service = QdrantService(collection_name="rag_chatbot")
