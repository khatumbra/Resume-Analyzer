from graph.state import ResumeState

from loaders.resume_loader import load_resume
from splitter.text_splitter import split_documents

from vectorstore.vector_store import create_vector_store
from retriever.retriever import get_retriever

from llm.llm_manger import load_llm

from analyzer.summary import generate_summary
from analyzer.skills import extract_skills
from analyzer.ats import analyze_ats
from analyzer.interview import generate_interview_questions
from analyzer.suggestions import generate_suggestions


def load_resume_node(state: ResumeState):

    print("\n[1] Loading Resume...")

    documents = load_resume(
        state["resume_path"]
    )

    return {
        "documents": documents
    }


def split_resume_node(state: ResumeState):

    print("\n[2] Splitting Resume...")

    chunks = split_documents(
        state["documents"]
    )

    print(f"Chunks created: {len(chunks)}")

    return {
        "chunks": chunks
    }


def create_vector_store_node(state: ResumeState):

    print("\n[3] Creating Vector Database...")

    create_vector_store(
        state["chunks"]
    )

    return {}


def retrieve_context_node(state: ResumeState):

    print("\n[4] Retrieving Resume Context...")

    retriever = get_retriever()

    docs = retriever.invoke(
        "candidate profile skills education "
        "experience projects certifications"
    )

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    print(f"Retrieved chunks: {len(docs)}")

    return {
        "context": context
    }


def analyze_summary_node(state: ResumeState):

    print("\n[5] Generating Summary...")

    llm = load_llm()

    result = generate_summary(
        llm,
        state["context"]
    )

    return {
        "summary": result
    }


def analyze_skills_node(state: ResumeState):

    print("\n[6] Extracting Skills...")

    llm = load_llm()
    result = extract_skills(
        llm,
        state["context"]
    )

    return {
        "skills": result
    }


def analyze_ats_node(state: ResumeState):

    print("\n[7] Analyzing ATS...")

    llm = load_llm()

    result = analyze_ats(
        llm,
        state["context"],
        state["job_description"]
    )

    return {
        "ats": result
    }


def analyze_interview_node(state: ResumeState):

    print("\n[8] Generating Interview Questions...")

    llm = load_llm()

    result = generate_interview_questions(
        llm,
        state["context"]
    )

    return {
        "interview_questions": result
    }


def analyze_suggestions_node(state: ResumeState):

    print("\n[9] Generating Suggestions...")

    llm = load_llm()

    result = generate_suggestions(
        llm,
        state["context"]
    )

    return {
        "suggestions": result
    }