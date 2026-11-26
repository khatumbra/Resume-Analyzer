# AI-Powered Resume Analyzer

An AI-powered Resume Analyzer built using Python, LangChain, LangGraph, RAG, and Large Language Models (LLMs).

The project is designed to analyze resumes and provide useful insights to help candidates improve their resumes.

## Features

- Resume analysis
- Skills analysis
- ATS-related suggestions
- Resume summary
- Interview question generation
- Resume improvement suggestions

## Technologies Used

- Python
- LangChain
- LangGraph
- Large Language Models (LLMs)
- Sentence Transformers
- ChromaDB
- Gradio

## Project Structure

```text
Resume_analyzer/
│
├── analyzer/       # Resume analysis modules
├── embeddings/     # Embedding management
├── graph/          # LangGraph workflow
├── llm/            # LLM management
├── loaders/        # Resume loading
├── prompts/        # Prompt templates
├── retriever/      # Document retrieval
├── splitter/       # Text splitting
├── ui/             # Gradio user interface
├── utils/          # Helper functions
├── vectorstore/    # Vector database operations
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Resume_analyzer
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

## Purpose

The goal of this project is to explore how Generative AI, RAG, and multi-step AI workflows can be used to make resume analysis more useful and efficient.