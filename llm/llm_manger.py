import threading

from langchain_ollama import ChatOllama
from config import LLM_MODEL


_llm = None
_llm_lock = threading.Lock()


def load_llm():

    global _llm

    if _llm is not None:
        return _llm

    with _llm_lock:

        if _llm is not None:
            return _llm

        print("=" * 50)
        print(f"Loading model: {LLM_MODEL}")
        print("=" * 50)

        _llm = ChatOllama(
            model=LLM_MODEL,
            temperature=0,
            num_predict=1024
        )

        print("=" * 50)
        print("Model loaded successfully!")
        print("=" * 50)

        return _llm


def preload_llm():
    return load_llm()