from typing import TypedDict


class ResumeState(TypedDict, total=False):

    # Input
    resume_path: str
    job_description: str

    # Resume processing
    documents: list
    chunks: list
    context: str

    # Analysis results
    summary: str
    skills: str
    ats: str
    interview_questions: str
    suggestions: str