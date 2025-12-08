from .qdrant_service import QdrantService
from ..config import settings
import tiktoken
from sentence_transformers import SentenceTransformer
from qdrant_client import models
import uuid
import openai
import asyncio

class RAGService:
    def __init__(self, qdrant_service: QdrantService):
        self.qdrant_service = qdrant_service
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2') 
        self.tokenizer = tiktoken.get_encoding("cl100k_base")

    def _get_embeddings(self, texts: list[str]) -> list[list[float]]:
        return self.encoder.encode(texts).tolist()

    async def process_query(self, source_text: str, query: str, use_skills: bool = False) -> str:
        """
        Processes a user query by:
        1. Embedding the query using the local model (384-dim).
        2. Searching for relevant chunks in Qdrant (AWAITING the async search).
        3. Generating an answer using an LLM (using OpenAI's API for generation).
        """

        # 1. Get embedding for the query 
        query_embedding = await asyncio.to_thread(self._get_embeddings, [query])
        query_embedding = query_embedding[0] 

        # 2. Search for relevant chunks in Qdrant (MUST AWAIT THE ASYNC CALL)
        search_results = await self.qdrant_service.search(vector=query_embedding)
        context = "\n".join([result.payload["text"] for result in search_results])

        # 3. Generate an answer using an LLM
        response = openai.OpenAI(api_key=settings.openai_api_key).chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Answer the user's question based on the provided context. If the context is empty, state that you cannot find relevant information."},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {query}"}
            ]
        )
        return response.choices[0].message.content

rag_service = RAGService(qdrant_service=QdrantService())
