from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from ingest import load_documents, chunk_documents
import os

def build_vectorstore():
    if os.path.exists("chroma_db"):
        print("Vector store already exists. Skipping embedding.")
        return

    print("Loading and chunking documents...")
    docs = load_documents()
    chunks = chunk_documents(docs)

    print("Embedding chunks — this may take a few minutes...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory="chroma_db"
    )
    print("Vector store saved to chroma_db/")

if __name__ == "__main__":
    build_vectorstore()