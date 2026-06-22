import os
import shutil

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# =====================================================
# CONFIG
# =====================================================

DATA_DIR = "data/aws"
VECTOR_DB_DIR = "vectordb"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# =====================================================
# LOAD DOCUMENTS
# =====================================================

documents = []

if not os.path.exists(DATA_DIR):
    raise Exception(f"Directory not found: {DATA_DIR}")

pdf_files = [
    f for f in os.listdir(DATA_DIR)
    if f.lower().endswith(".pdf")
]

if not pdf_files:
    raise Exception(
        f"No PDF files found inside {DATA_DIR}"
    )

print(f"\nFound {len(pdf_files)} PDF files\n")

for pdf in pdf_files:

    path = os.path.join(DATA_DIR, pdf)

    print(f"Loading: {pdf}")

    loader = PyPDFLoader(path)

    pages = loader.load()

    documents.extend(pages)

print(f"\nLoaded {len(documents)} pages")

# =====================================================
# SPLIT INTO CHUNKS
# =====================================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

# =====================================================
# EMBEDDINGS
# =====================================================

print("\nLoading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

# =====================================================
# CLEAN OLD VECTOR DB
# =====================================================

if os.path.exists(VECTOR_DB_DIR):
    print("\nRemoving existing vector database...")
    shutil.rmtree(VECTOR_DB_DIR)

# =====================================================
# CREATE CHROMA DB
# =====================================================

print("\nCreating vector database...")

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=VECTOR_DB_DIR,
)

print("\nSUCCESS")
print(f"Indexed {len(chunks)} chunks")
print(f"Saved to {VECTOR_DB_DIR}")
