import os

from dotenv import load_dotenv

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI

from tavily import TavilyClient

# =====================================================
# CONFIG
# =====================================================

load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not NVIDIA_API_KEY:
    raise Exception("NVIDIA_API_KEY missing in .env")

if not TAVILY_API_KEY:
    raise Exception("TAVILY_API_KEY missing in .env")

VECTOR_DB_DIR = "vectordb"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHAT_MODEL = "meta/llama-3.3-70b-instruct"

BASE_URL = "https://integrate.api.nvidia.com/v1"

SIMILARITY_THRESHOLD = 1.2

# =====================================================
# LOAD EMBEDDINGS
# =====================================================

print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

# =====================================================
# LOAD VECTOR DB
# =====================================================

print("Loading vector database...")

db = Chroma(
    persist_directory=VECTOR_DB_DIR,
    embedding_function=embeddings
)

# =====================================================
# NVIDIA NIM
# =====================================================

print("Connecting to NVIDIA NIM...")

llm = ChatOpenAI(
    model=CHAT_MODEL,
    api_key=NVIDIA_API_KEY,
    base_url=BASE_URL,
    temperature=0.2,
    max_tokens=1200,
)

# =====================================================
# TAVILY
# =====================================================

tavily = TavilyClient(
    api_key=TAVILY_API_KEY
)

# =====================================================
# KB SEARCH
# =====================================================

def search_kb(question):

    try:

        results = db.similarity_search_with_score(
            question,
            k=5
        )

        if not results:
            return False, "", []

        best_score = results[0][1]

        print(f"\nBest similarity score: {best_score}")

        if best_score > SIMILARITY_THRESHOLD:
            return False, "", []

        context = "\n\n".join(
            doc.page_content
            for doc, score in results
        )

        docs = [
            doc
            for doc, score in results
        ]

        return True, context, docs

    except Exception as e:

        print(f"KB Search Error: {e}")

        return False, "", []

# =====================================================
# WEB SEARCH
# =====================================================

def search_web(question):

    print("\nSearching the web...")

    response = tavily.search(
        query=question,
        search_depth="advanced",
        max_results=5
    )

    results = response.get(
        "results",
        []
    )

    context = ""

    for item in results:

        context += f"""
TITLE:
{item.get('title','')}

URL:
{item.get('url','')}

CONTENT:
{item.get('content','')}

-----------------------------------------
"""

    return context, results

# =====================================================
# MAIN LOOP
# =====================================================

print("\n" + "=" * 80)
print("HYBRID RAG READY")
print("=" * 80)

print("\nType 'exit' to quit.")

while True:

    question = input("\nQuestion: ").strip()

    if question.lower() in ["exit", "quit"]:
        break

    # ---------------------------------
    # SEARCH KB
    # ---------------------------------

    kb_found, kb_context, kb_docs = search_kb(
        question
    )

    web_context = ""
    web_sources = []

    if kb_found:

        print("\nUsing Knowledge Base")

        prompt = f"""
You are an expert assistant.

Answer ONLY from the supplied knowledge base.

KNOWLEDGE BASE:

{kb_context}

QUESTION:

{question}

ANSWER:
"""

    else:

        print("\nKnowledge Base miss.")
        print("Falling back to Web Search.")

        web_context, web_sources = search_web(
            question
        )

        prompt = f"""
You are an expert research assistant.

Answer using the web search results.

QUESTION:
{question}

WEB SEARCH RESULTS:

{web_context}

Provide a clear answer.

At the end mention:
'Source: Web Search'
"""

    # ---------------------------------
    # GENERATE RESPONSE
    # ---------------------------------

    try:

        response = llm.invoke(prompt)

        print("\n")
        print("=" * 80)
        print("ANSWER")
        print("=" * 80)

        print(response.content)

        print("\n")

        # ---------------------------------
        # KB SOURCES
        # ---------------------------------

        if kb_found:

            print("=" * 80)
            print("KNOWLEDGE BASE SOURCES")
            print("=" * 80)

            shown = set()

            for idx, doc in enumerate(
                kb_docs,
                start=1
            ):

                source = doc.metadata.get(
                    "source",
                    "Unknown"
                )

                page = doc.metadata.get(
                    "page",
                    "N/A"
                )

                key = f"{source}-{page}"

                if key in shown:
                    continue

                shown.add(key)

                print(
                    f"{idx}. {source} (page {page})"
                )

        # ---------------------------------
        # WEB SOURCES
        # ---------------------------------

        else:

            print("=" * 80)
            print("WEB SOURCES")
            print("=" * 80)

            for idx, src in enumerate(
                web_sources,
                start=1
            ):

                print(
                    f"{idx}. {src.get('title','No Title')}"
                )

                print(
                    f"   {src.get('url','No URL')}"
                )

                print()

    except Exception as e:

        print("\nERROR")
        print(str(e))