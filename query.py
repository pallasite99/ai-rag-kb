import os

from dotenv import load_dotenv

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI

# =====================================================
# CONFIG
# =====================================================

load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")

if not NVIDIA_API_KEY:
    raise Exception(
        "NVIDIA_API_KEY not found in .env file"
    )

VECTOR_DB_DIR = "vectordb"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHAT_MODEL = "meta/llama-3.3-70b-instruct"

BASE_URL = "https://integrate.api.nvidia.com/v1"

# =====================================================
# LOAD VECTOR DB
# =====================================================

print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

print("Loading vector database...")

db = Chroma(
    persist_directory=VECTOR_DB_DIR,
    embedding_function=embeddings
)

retriever = db.as_retriever(
    search_kwargs={"k": 5}
)

# =====================================================
# NVIDIA NIM LLM
# =====================================================

llm = ChatOpenAI(
    model=CHAT_MODEL,
    api_key=NVIDIA_API_KEY,
    base_url=BASE_URL,
    temperature=0.2,
    max_tokens=1024,
)

print("\nRAG System Ready")
print("Type 'exit' to quit\n")

# =====================================================
# CHAT LOOP
# =====================================================

while True:

    question = input("\nQuestion: ")

    if question.lower() in ["exit", "quit"]:
        break

    docs = retriever.invoke(question)

    if not docs:
        print("\nNo relevant documents found.")
        continue

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the supplied context.

If the answer cannot be found in the context,
say:

"I could not find that information in the knowledge base."

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    try:

        response = llm.invoke(prompt)

        print("\n" + "=" * 80)
        print("ANSWER")
        print("=" * 80)

        print(response.content)

        print("\n" + "=" * 80)
        print("SOURCES")
        print("=" * 80)

        for idx, doc in enumerate(docs, start=1):

            source = doc.metadata.get(
                "source",
                "Unknown"
            )

            page = doc.metadata.get(
                "page",
                "N/A"
            )

            print(
                f"{idx}. {source} (page {page})"
            )

    except Exception as e:

        print("\nERROR:")
        print(str(e))