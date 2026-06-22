# AI RAG KB

> A production-ready Hybrid Retrieval-Augmented Generation (RAG) knowledge base powered by NVIDIA NIM, ChromaDB, LangChain, and Tavily Search.

AI RAG KB combines:

* 📚 Internal Knowledge Base Search
* 🌐 Live Web Search Fallback
* 🧠 NVIDIA NIM Large Language Models
* 🔍 Semantic Vector Search
* 📄 PDF Knowledge Ingestion
* ⚡ Hybrid RAG Architecture

The system first attempts to answer questions using your private knowledge base. If no relevant information is found, it automatically searches the web and generates an informed response using NVIDIA-hosted foundation models.

---

# ✨ Features

## Internal Knowledge Base

* PDF document ingestion
* Semantic chunking
* Vector embeddings
* ChromaDB vector storage
* Source attribution

## Hybrid Retrieval

* Query internal knowledge base first
* Confidence-based routing
* Automatic web fallback
* Tavily Search integration

## NVIDIA AI Integration

* OpenAI-compatible NVIDIA NIM APIs
* Llama 3.3 support
* DeepSeek support
* Nemotron support
* Streaming-ready architecture

## Source Transparency

* Knowledge base citations
* PDF page references
* Web source URLs
* Retrieval diagnostics

---

# 🏗 Architecture

```text
                 ┌─────────────────┐
                 │ User Question   │
                 └────────┬────────┘
                          │
                          ▼
                 ┌─────────────────┐
                 │ Chroma VectorDB │
                 └────────┬────────┘
                          │
              ┌───────────┴───────────┐
              │                       │
              ▼                       ▼
      Relevant Match?            No Match
              │                       │
              ▼                       ▼
      Knowledge Base          Tavily Search
           Context               Context
              │                       │
              └───────────┬───────────┘
                          ▼
                 ┌─────────────────┐
                 │ NVIDIA NIM LLM  │
                 └────────┬────────┘
                          ▼
                   Final Answer
```

---

# 🛠 Tech Stack

| Component              | Technology            |
| ---------------------- | --------------------- |
| LLM                    | NVIDIA NIM            |
| Framework              | LangChain             |
| Embeddings             | Sentence Transformers |
| Vector Database        | ChromaDB              |
| Document Loader        | PyPDF                 |
| Search                 | Tavily                |
| Environment Management | Python Dotenv         |
| Future UI              | Streamlit             |

---

# 📁 Project Structure

```text
ai-rag-kb/
│
├── data/
│   ├── aws/
│   ├── security/
│   ├── legal/
│   └── gsu/
│
├── vectordb/
│
├── ingest.py
├── query.py
├── web_search.py
├── requirements.txt
├── .env
└── README.md
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/pallasite99/ai-rag-kb.git

cd ai-rag-kb
```

## Create Virtual Environment

### Windows

```powershell
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -U \
langchain \
langchain-openai \
langchain-community \
langchain-huggingface \
langchain-text-splitters \
chromadb \
sentence-transformers \
pypdf \
tavily-python \
python-dotenv
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
NVIDIA_API_KEY=nvapi-your-key

TAVILY_API_KEY=tvly-your-key
```

---

# 📚 Ingest Documents

Place PDF files inside:

```text
data/aws/
```

Example:

```text
data/aws/
├── AWS_Bedrock_Guide.pdf
├── AWS_AI_Practitioner_Notes.pdf
└── Nova_Models.pdf
```

Run ingestion:

```bash
python ingest.py
```

Expected output:

```text
Found 3 PDF files

Loaded 250 pages

Created 850 chunks

SUCCESS

Indexed 850 chunks
```

---

# 💬 Query Knowledge Base

Start the chatbot:

```bash
python query.py
```

Example:

```text
Question:
What is Amazon Bedrock?
```

Response:

```text
Amazon Bedrock is a fully managed AWS service that provides
access to foundation models through a unified API...
```

---

# 🌐 Hybrid Web Search

When the knowledge base cannot answer a question:

```text
Knowledge Base Miss

Searching Web...
```

The system automatically:

1. Performs Tavily Search
2. Retrieves relevant content
3. Sends context to NVIDIA NIM
4. Generates a response
5. Displays source URLs

---

# 📄 Example Use Cases

## AWS Certification Preparation

Upload:

* AWS AI Practitioner Notes
* Bedrock Documentation
* SageMaker Documentation

Ask:

```text
Explain Amazon Nova Pro.
```

---

## Security Research

Upload:

* OWASP Top 10
* CWE Documentation
* Internal Security Policies

Ask:

```text
How can I mitigate SSRF attacks?
```

---

## Legal Knowledge Base

Upload:

* Notices
* Contracts
* Evidence PDFs

Ask:

```text
What are the obligations mentioned in this agreement?
```

---

## Academic Research

Upload:

* Research Papers
* Course Notes
* Textbooks

Ask:

```text
Summarize the findings of this paper.
```

---

# 🔮 Roadmap

## Phase 1

* [x] PDF ingestion
* [x] ChromaDB integration
* [x] NVIDIA NIM integration
* [x] Tavily web search
* [x] Hybrid retrieval

## Phase 2

* [ ] Streamlit UI
* [ ] Drag-and-drop document upload
* [ ] Multi-collection support
* [ ] Chat history
* [ ] Conversation memory

## Phase 3

* [ ] User authentication
* [ ] RBAC
* [ ] API endpoints
* [ ] Docker deployment
* [ ] Kubernetes deployment

## Phase 4

* [ ] Agentic workflows
* [ ] Multi-agent architecture
* [ ] Automated document enrichment
* [ ] Knowledge graph integration

---

# 📈 Future Enhancements

* Hybrid Search (BM25 + Vector Search)
* Re-ranking Models
* Multi-modal RAG
* Image Retrieval
* Audio Transcription
* YouTube Knowledge Extraction
* Graph RAG
* Security Intelligence Modules

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Open a pull request

---

# 📜 License

MIT License

---

# 👨‍💻 Author

**Salil Apte**

MS Computer Science
Georgia State University

Founder, Celestium TechLabs

GitHub: https://github.com/pallasite99

---

⭐ If this project helps you, consider starring the repository.
