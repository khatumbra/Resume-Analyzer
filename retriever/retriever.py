from vectorstore.vector_store import get_vector_store


def get_retriever():

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={
            "k": 5
        }
    )

    return retriever