from .qdrant_service import QdrantService
import openai
from ..config import settings
import tiktoken
from qdrant_client import models
import uuid
from claude_agent_sdk import ClaudeSDKClient

class RAGService:
    def __init__(self, qdrant_service: QdrantService):
        self.qdrant_service = qdrant_service
        self.openai_client = openai.OpenAI(api_key=settings.openai_api_key)
        self.claude_client = ClaudeSDKClient()
        self.tokenizer = tiktoken.get_encoding("cl100k_base")

    def _split_text(self, text: str, max_tokens: int = 512) -> list[str]:
        tokens = self.tokenizer.encode(text)
        chunks = []
        for i in range(0, len(tokens), max_tokens):
            chunk = tokens[i:i + max_tokens]
            chunks.append(self.tokenizer.decode(chunk))
        return chunks

    def _get_embeddings(self, texts: list[str]) -> list[list[float]]:
        response = self.openai_client.embeddings.create(
            input=texts,
            model="text-embedding-ada-002"
        )
        return [item.embedding for item in response.data]

    async def _summarize_with_claude(self, text: str) -> str:
        summarizer_agent = self.claude_client.client.beta.chat.completions.create(
            model="claude-3-opus-20240229",
            messages=[
                {"role": "system", "content": "You are a summarization expert. Summarize the following text."},
                {"role": "user", "content": text}
            ]
        )
        return await self.claude_client.client.beta.chat.completions.create(summarizer_agent)

    async def process_query(self, source_text: str, query: str, use_skills: bool = False) -> str:
        """
        Processes a user query by:
        1. Splitting the source text into chunks.
        2. Embedding the chunks and the query.
        3. Storing the chunks in Qdrant.
        4. Searching for relevant chunks in Qdrant.
        5. Optionally summarizing the context with Claude.
        6. Generating an answer using an LLM.
        """
        # 1. Split the source text into chunks
        chunks = self._split_text(source_text)

        # 2. Get embeddings for the chunks
        chunk_embeddings = self._get_embeddings(chunks)

        # 3. Store the chunks in Qdrant
        points = [
            models.PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={"text": chunk}
            )
            for chunk, embedding in zip(chunks, chunk_embeddings)
        ]
        self.qdrant_service.add_points(points)

        # 4. Get embedding for the query and search for relevant chunks
        query_embedding = self._get_embeddings([query])[0]
        search_results = self.qdrant_service.search(vector=query_embedding)
        context = "\n".join([result.payload["text"] for result in search_results])

        # 5. Optionally summarize the context with Claude
        if use_skills:
            context = await self._summarize_with_claude(context)

        # 6. Generate an answer using an LLM
        response = self.openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Answer the user's question based on the provided context."},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {query}"}
            ]
        )
        return response.choices[0].message.content

rag_service = RAGService(qdrant_service=QdrantService(collection_name="rag_chatbot"))
