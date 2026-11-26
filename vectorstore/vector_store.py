import os
import shutil

from langchain_chroma import Chroma

from config import VECTOR_DB
from embeddings.embedding_manager import get_embeddings


COLLECTION_NAME = "resume_collection"


def create_vector_store(chunks):
    """
    Create a fresh ChromaDB from resume chunks.
    """

    print("Creating vector database...")

    # Remove old database
    if os.path.exists(VECTOR_DB):

        shutil.rmtree(VECTOR_DB)

    embeddings = get_embeddings()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=VECTOR_DB,
        collection_name=COLLECTION_NAME
    )

    print("Vector database created successfully.")

    return vector_store


def get_vector_store():
    """
    Load existing ChromaDB.
    """

    embeddings = get_embeddings()

    vector_store = Chroma(
        persist_directory=VECTOR_DB,
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME
    )

    return vector_store