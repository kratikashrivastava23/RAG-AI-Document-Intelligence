
# RAG.ai — Intelligent Document Q&A System

A Retrieval-Augmented Generation (RAG) application that enables users to interact with PDF documents through natural language queries and receive context-aware AI-generated responses.

The system combines semantic search, vector embeddings, and Large Language Models (LLMs) to retrieve relevant document information and generate grounded responses.

## Features

- PDF document upload and processing
- Multi-document question answering
- Text chunking and vector embedding generation
- Semantic similarity search
- Context-aware AI response generation
- Source citations for retrieved information
- Persistent vector storage using ChromaDB
- Interactive Streamlit user interface
- Real-time streaming of AI-generated responses
- Document management with automatic indexing
- Duplicate document chunk prevention
- Chat history and recent query tracking
- Downloadable conversation history
- Custom dark-themed dashboard
- Command-line interface for document ingestion and querying

## Application Preview

### Interactive Dashboard

![Dashboard](screenshots/dashboard.png)

### Document Upload and Knowledge Base

![Document Upload](screenshots/document-upload.png)

### AI-Powered Document Question Answering

![Query Response](screenshots/query-response.png)


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | RAG pipeline and document processing |
| ChromaDB | Vector database and similarity search |
| Groq API | LLM inference |
| GPT-OSS-20B | Response generation |
| Streamlit | Interactive user interface |
| PyPDF | PDF document processing |

## System Architecture

```mermaid
flowchart TD
    A[PDF Documents] --> B[Document Processing]
    B --> C[Text Chunking]
    C --> D[Embedding Generation]
    D --> E[(ChromaDB)]
    F[User Query] --> G[Query Embedding]
    G --> H[Semantic Search]
    E --> H
    H --> I[Retrieved Context]
    I --> J[Large Language Model]
    F --> J
    J --> K[Response with Sources]
```

## How It Works

1. PDF documents are loaded and processed.
2. Document text is divided into smaller chunks.
3. Text chunks are converted into vector embeddings.
4. Embeddings are stored in ChromaDB.
5. User queries are matched against stored embeddings.
6. Relevant document chunks are retrieved.
7. The LLM generates a response using the retrieved context.

## Project Structure

```text
rag-ai/
├── app.py
├── get_embedding_function.py
├── populate_database.py
├── query_data.py
├── test_rag.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd rag-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the application

```bash
streamlit run app.py
```

## Key Concepts Demonstrated

- Retrieval-Augmented Generation (RAG)
- Large Language Model integration
- Vector databases
- Semantic similarity search
- Prompt engineering
- Document processing
- Context-based response generation

## Use Cases

- Academic document assistance
- Research paper exploration
- Knowledge base question answering
- Information retrieval from lengthy documents

## Testing

The project includes seven automated tests using Pytest.

Test coverage includes:

- Document chunking and chunk size validation
- Metadata preservation
- Unique chunk ID generation
- Chunk ID formatting
- Empty document handling
- Duplicate chunk prevention
- Mocked RAG query pipeline validation

Run the tests using:

```bash
python -m pytest test_rag.py -v
```

**Test Results:** 7 passed, 0 failed.

## Development Environment

- Python 3.13.17
- Windows 11
- Visual Studio Code

Dependencies are version-pinned in requirements.txt.


## Future Enhancements

- Support for additional document formats
- Hybrid keyword and semantic search
- Conversational memory
- Retrieval reranking
- RAG performance evaluation

## Author

**Kratika Shrivastava**

B.Tech — Computer Science and Engineering

Interested in Artificial Intelligence, Machine Learning, and Generative AI.

[GitHub Profile](https://github.com/kratikashrivastava23)
