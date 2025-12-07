import pytest
from unittest.mock import MagicMock, patch, AsyncMock
from ..src.services.rag_service import RAGService
from ..src.services.qdrant_service import QdrantService
from qdrant_client import models

@pytest.fixture
def mock_qdrant_service():
    return MagicMock(spec=QdrantService)

@pytest.mark.asyncio
@patch('openai.OpenAI')
@patch('claude_agent_sdk.ClaudeSDKClient')
async def test_process_query(mock_claude_sdk_client_class, mock_openai_class, mock_qdrant_service):
    # Mock the OpenAI client and its methods
    mock_openai_client = mock_openai_class.return_value
    mock_openai_client.embeddings.create.return_value.data = [
        MagicMock(embedding=[0.1, 0.2, 0.3]),
        MagicMock(embedding=[0.4, 0.5, 0.6]),
    ]
    mock_openai_client.chat.completions.create.return_value.choices[0].message.content = "This is the answer."

    # Mock the Claude client and its methods
    mock_claude_sdk_client = mock_claude_sdk_client_class.return_value
    mock_claude_sdk_client.client.beta.chat.completions.create = AsyncMock(return_value="This is the summary.")

    # Mock the Qdrant service search results
    mock_qdrant_service.search.return_value = [
        models.ScoredPoint(id="1", version=1, score=0.9, payload={"text": "This is a relevant chunk."})]

    rag_service = RAGService(qdrant_service=mock_qdrant_service)
    # We need to manually set the clients on the service because they are created in the constructor
    rag_service.openai_client = mock_openai_client
    rag_service.claude_client = mock_claude_sdk_client
    
    source_text = "This is a test document. It contains some information."
    query = "What is this?"
    
    # Test without skills
    result = await rag_service.process_query(source_text, query, use_skills=False)
    assert result == "This is the answer."
    mock_qdrant_service.add_points.assert_called()
    mock_qdrant_service.search.assert_called()
    mock_openai_client.embeddings.create.assert_called()
    mock_openai_client.chat.completions.create.assert_called()
    mock_claude_sdk_client.client.beta.chat.completions.create.assert_not_called()
    
    # Reset mocks
    mock_claude_sdk_client.reset_mock()

    # Test with skills
    result = await rag_service.process_query(source_text, query, use_skills=True)
    assert result == "This is the answer."
    mock_claude_sdk_client.client.beta.chat.completions.create.assert_called()

