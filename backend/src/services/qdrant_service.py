from qdrant_client import QdrantClient # <-- Reverting to SYNC client
from qdrant_client.http import models
from ..config import settings
import asyncio # We need this import for the wrapper

class QdrantService:
    def __init__(self, collection_name=None):
        self.client = QdrantClient(host="localhost", port=6333) 
        self.collection_name = "textbook_collection"

    async def search(self, vector, limit=3): 
        try:
            # FIX: Execute the synchronous client.search() in a separate thread 
            # to prevent blocking and bypass the AsyncQdrant client errors.
            results = await asyncio.to_thread(
                self.client.search,
                collection_name=self.collection_name,
                query_vector=vector,
                limit=limit
            )
            return results
        except Exception as e:
            print(f"Detailed Qdrant Search Error: {e}")
            return []

    def add_points(self, points):
        pass

qdrant_service = QdrantService()
