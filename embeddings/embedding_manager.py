from langchain_huggingface import HuggingFaceEmbeddings

from config import EMBEDDING_MODEL


_embeddings = None


def get_embeddings():
    """
    Load embedding model only once.
    """

    global _embeddings

    if _embeddings is not None:
        return _embeddings

    print("Loading embedding model...")

    _embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    print("Embedding model loaded.")

    return _embeddings