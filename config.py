import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

RESUME_DIR = os.path.join(DATA_DIR, "resumes")

VECTOR_DB = os.path.join(DATA_DIR, "vector_db")

# Text splitting
CHUNK_SIZE = 200
CHUNK_OVERLAP = 50

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# LLM
LLM_MODEL = "llama3:8b"