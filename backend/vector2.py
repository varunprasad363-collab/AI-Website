from openai import OpenAI
import chromadb
import os
from backend.extract import process_pdf

client = OpenAI(
    api_key="YOUR_API_KEY_HERE"
)

VECTOR_DB = None

# directory where vector database is stored
DB_PATH = "data/vector_db"


def get_embedding(text):

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    return response.data[0].embedding


def build_vector_database():

    global VECTOR_DB

    # persistent client (saves database on disk)
    chroma_client = chromadb.PersistentClient(path=DB_PATH)

    try:
        # try loading existing collection
        VECTOR_DB = chroma_client.get_collection("pdf_collection")

        print("Vector DB already exists. Loading existing database.")

        return

    except:

        print("No vector DB found. Creating new database.")


    # process pdf only if database not found
    chunks = process_pdf()

    embeddings = []

    for chunk in chunks:

        emb = get_embedding(chunk)

        embeddings.append(emb)


    collection = chroma_client.create_collection(
        name="pdf_collection"
    )

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=[str(i) for i in range(len(chunks))]
    )

    VECTOR_DB = collection

    print("Vector database created successfully.")


def search_chunks(question):

    query_embedding = get_embedding(question)

    results = VECTOR_DB.query(
        query_embeddings=[query_embedding],
        n_results=6,
        include=["documents"]
    )

    return results["documents"][0]