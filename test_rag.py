
import pytest
from unittest.mock import MagicMock, patch
from langchain_core.documents import Document

from populate_database import (
    split_documents,
    calculate_chunk_ids,
    add_to_chroma,
)
from query_data import query_rag


@pytest.fixture
def sample_documents():
    return [
        Document(
            page_content="Artificial Intelligence " * 100,
            metadata={"source": "sample.pdf", "page": 0},
        ),
        Document(
            page_content="Machine Learning " * 100,
            metadata={"source": "sample.pdf", "page": 1},
        ),
    ]


def test_document_chunking(sample_documents):
    chunks = split_documents(sample_documents)

    assert len(chunks) > len(sample_documents)
    assert all(len(chunk.page_content) <= 800 for chunk in chunks)


def test_chunk_metadata(sample_documents):
    chunks = split_documents(sample_documents)

    for chunk in chunks:
        assert "source" in chunk.metadata
        assert "page" in chunk.metadata


def test_unique_chunk_ids(sample_documents):
    chunks = split_documents(sample_documents)
    chunks = calculate_chunk_ids(chunks)

    ids = [chunk.metadata["id"] for chunk in chunks]

    assert len(ids) == len(set(ids))


def test_chunk_id_format(sample_documents):
    chunks = calculate_chunk_ids(sample_documents)

    assert chunks[0].metadata["id"] == "sample.pdf:0:0"
    assert chunks[1].metadata["id"] == "sample.pdf:1:0"


def test_empty_document_list():
    assert split_documents([]) == []


@patch("populate_database.get_embedding_function")
@patch("populate_database.Chroma")
def test_duplicate_chunk_prevention(
    mock_chroma, mock_embeddings, sample_documents
):
    chunks = calculate_chunk_ids(
        split_documents(sample_documents)
    )

    database = mock_chroma.return_value
    database.get.return_value = {
        "ids": [chunk.metadata["id"] for chunk in chunks]
    }

    add_to_chroma(chunks)

    database.add_documents.assert_not_called()


@patch("query_data.get_embedding_function")
@patch("query_data.Chroma")
@patch("query_data.ChatGroq")
def test_rag_query(mock_llm, mock_chroma, mock_embeddings):
    document = Document(
        page_content="Python is a programming language.",
        metadata={"id": "sample.pdf:0:0"},
    )

    database = mock_chroma.return_value
    database.similarity_search_with_score.return_value = [
        (document, 0.1)
    ]

    model = mock_llm.return_value
    model.invoke.return_value = MagicMock(
        content="Python is a programming language."
    )

    response = query_rag("What is Python?")

    assert response == "Python is a programming language."

    database.similarity_search_with_score.assert_called_once_with(
        "What is Python?", k=5
    )

    model.invoke.assert_called_once()
