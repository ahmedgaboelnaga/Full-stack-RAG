# Rabbit RAG: Full-Stack Knowledge Base 🐰

Rabbit RAG is a full-stack Retrieval-Augmented Generation (RAG) application that acts as an intelligent knowledge base for rabbit breeds. Users can query information about various rabbit breeds, and the application retrieves contextually relevant information from embedded documents (PDFs/TXTs) to provide accurate answers using a Google Gemini AI model.

This project demonstrates the end-to-end development of an AI-powered application, covering data ingestion, vector storage, agentic backend interactions, and a clean user-facing frontend.

## 🌟 Key Features

- **Retrieval-Augmented Generation (RAG):** Uses a robust RAG pipeline to ground AI responses in actual document sources.
- **Pydantic AI Integration:** Employs `pydantic-ai` to build an agent equipped with tool-calling capabilities to search the knowledge base.
- **FastAPI Backend:** A high-performance, asynchronous REST API serving the RAG agent.
- **Streamlit Frontend:** A modern, interactive web interface for seamless user querying and displaying source citations.
- **Vector Search:** Uses **LanceDB** for efficient, local vector embedding storage and retrieval.
- **Automated Data Ingestion:** Scripts to convert PDFs to text and ingest them into the vector database using Google's text embeddings.

---

## 🏗️ Architecture

The following Mermaid diagram illustrates the application architecture and data flow:

```mermaid
sequenceDiagram
    participant User
    participant Streamlit
    participant FastAPI
    participant PydanticAI
    participant LanceDB
    participant Gemini

    User->>Streamlit: Ask about rabbit breeds
    Streamlit->>FastAPI: POST /ask {prompt}
    FastAPI->>PydanticAI: Run agent with prompt
    PydanticAI->>LanceDB: Search tools: query vectors
    LanceDB-->>PydanticAI: Return Top-K context docs
    PydanticAI->>Gemini: Generate answer using context
    Gemini-->>PydanticAI: RagResponse (Answer + Sources)
    PydanticAI-->>FastAPI: RagResponse
    FastAPI-->>Streamlit: JSON response
    Streamlit-->>User: Render answer with expandable source paths
```

---

## 🛠️ Tech Stack

| Component | Technology |
| --- | --- |
| **Frontend** | Streamlit |
| **Backend API** | FastAPI, Uvicorn |
| **AI Framework** | Pydantic AI |
| **LLM / Embeddings** | Google Gemini 2.5 Flash Lite / gemini-embedding-001 |
| **Vector Database** | LanceDB |
| **Data Processing** | pypdf |
| **Package Manager** | `uv` / `pip` |

---

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone <your-github-repo-url>
cd full_stack_rag_app
```

### 2. Set up the Environment
Ensure you have Python 3.13+ installed. This project uses `uv` for lightning-fast package management, but you can also use standard `pip`.

Using `uv` (Recommended):
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv sync
```

Using `pip`:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r pyproject.toml # or manually install dependencies listed
```

### 3. Environment Variables
Create a `.env` file in the root directory and add your Google API key:
```env
GOOGLE_API_KEY=your_google_api_key_here
RAG_API_URL=http://127.0.0.1:8002/ask
```

---

## 📚 Data Ingestion

To populate the vector database with knowledge:

1. **Add PDFs:** Place your rabbit breed PDFs in the `data/pdf/` directory.
2. **Extract Text:** Convert the PDFs to text format.
   ```bash
   python pdfs_to_txt.py
   ```
3. **Embed and Ingest:** Embed the text and load it into LanceDB.
   ```bash
   python ingestion.py
   ```
   *(Note: The ingestion script sets a delay to respect API rate limits. You can adjust this as needed in `ingestion.py`)*

---

## 🏃‍♂️ Running the Application

You need to run both the backend API and the frontend application simultaneously.

### Start the Backend API (FastAPI)
```bash
uvicorn api:app --reload --port 8002
```
*The API will be available at http://127.0.0.1:8002. You can access the Swagger UI documentation at http://127.0.0.1:8002/docs.*

### Start the Frontend (Streamlit)
Open a new terminal window/tab:
```bash
streamlit run frontend/app.py
```
*The Streamlit interface will automatically open in your default browser at http://localhost:8501.*

---

## 📸 Interface Preview

*(Once running, the web interface presents a clean, simple chat interface where you can ask rabbit-related queries. It displays the AI's response along with the exact source file used for grounding.)*

> **Note:** If you're adapting this project, simply place your own domain-specific PDFs in `data/pdf/`, adjust the System Prompt in `backend/rag.py` to reflect your new domain, and run the ingestion process!

---
*Developed with ❤️ as a portfolio project demonstrating modern AI Engineering practices.*
