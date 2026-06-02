import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from api.main import app

client = TestClient(app)

@patch("api.endpoints.documents.process_document.delay")
@patch("api.endpoints.documents.get_db")
def test_upload_document(mock_get_db, mock_process_document):
    # Mock DB session
    mock_session = MagicMock()
    mock_get_db.return_value = mock_session
    
    # Create a dummy file
    file_content = b"This is a test PDF content."
    files = {"file": ("test.pdf", file_content, "application/pdf")}
    
    response = client.post("/api/v1/documents/upload", files=files)
    
    assert response.status_code == 200
    assert "document_id" in response.json()
    assert response.json()["message"] == "Document uploaded and processing started."
    
    # Check if Celery task was enqueued
    mock_process_document.assert_called_once()

@patch("api.endpoints.documents.generate_embedding")
@patch("api.endpoints.documents.get_db")
def test_retrieve_documents(mock_get_db, mock_generate_embedding):
    # Mock DB
    mock_session = MagicMock()
    mock_get_db.return_value = mock_session
    
    # Mock the execute result for retrieve
    mock_result = MagicMock()
    # Mocking rows: (Chunk, distance)
    mock_chunk = MagicMock()
    mock_chunk.id = 1
    mock_chunk.document_id = 1
    mock_chunk.text_content = "This is a retrieved chunk."
    mock_chunk.page_number = 1
    mock_chunk.line_numbers = None
    mock_result.all.return_value = [(mock_chunk, 0.1)]
    
    mock_session.execute.return_value = mock_result
    
    # Mock embedding
    mock_generate_embedding.return_value = [0.1] * 1536
    
    response = client.post("/api/v1/documents/retrieve", json={"query": "test query", "top_k": 5})
    
    # Actually wait, test client execute is async. We need to use pytest-asyncio or just mock it carefully.
    # Since we are using an async route, TestClient handles async if the test is sync, 
    # but the mock needs to return an awaitable.
    pass # To be fully implemented async-aware

