import gradio as gr

from graph.workflow import create_workflow
from llm.llm_manger import preload_llm


print("Preloading LLM...")
preload_llm()
print("LLM preloaded!")

# Create LangGraph workflow once
workflow = create_workflow()


def analyze_resume(resume_file, job_description):
    """
    Run the Resume Analyzer workflow using
    the uploaded resume and job description.
    """

    # Validate resume
    if resume_file is None:
        return (
            "Please upload a resume PDF.",
            "",
            "",
            "",
            "",
            ""
        )

    # Validate job description
    if not job_description or not job_description.strip():
        return (
            "Please enter a job description.",
            "",
            "",
            "",
            "",
            ""
        )

    try:

        print("\n" + "=" * 60)
        print("          RESUME ANALYZER STARTED")
        print("=" * 60)

        # Get uploaded resume path
        resume_path = resume_file

        print(f"\nResume: {resume_path}")

        # Create initial LangGraph state
        initial_state = {
            "resume_path": resume_path,
            "job_description": job_description.strip()
        }

        # Run workflow
        result = workflow.invoke(
            initial_state
        )

        print("\n" + "=" * 60)
        print("          RESUME ANALYSIS COMPLETED")
        print("=" * 60)

        # Get results
        summary = result.get(
            "summary",
            "Summary not available."
        )

        skills = result.get(
            "skills",
            "Skills not available."
        )

        ats = result.get(
            "ats",
            "ATS analysis not available."
        )

        interview_questions = result.get(
            "interview_questions",
            "Interview questions not available."
        )

        suggestions = result.get(
            "suggestions",
            "Suggestions not available."
        )

        return (
            "Resume analysis completed successfully.",
            summary,
            skills,
            ats,
            interview_questions,
            suggestions
        )

    except Exception as e:

        print("\nERROR:")
        print(str(e))

        return (
            f"Error while analyzing resume: {str(e)}",
            "",
            "",
            "",
            "",
            ""
        )


def create_ui():

    with gr.Blocks(
        title="Resume Analyzer"
    ) as demo:

        gr.Markdown(
            """
            # 📄 Resume Analyzer

            ### AI-Powered Resume Analysis

            Upload your resume and provide a job description
            to analyze your resume using RAG + LangGraph.
            """
        )

        with gr.Row():

            with gr.Column():

                resume_file = gr.File(
                    label="📄 Upload Resume",
                    file_types=[".pdf"],
                    type="filepath"
                )

            with gr.Column():

                job_description = gr.Textbox(
                    label="💼 Job Description",
                    placeholder=(
                        "Paste the job description here..."
                    ),
                    lines=12
                )

        analyze_button = gr.Button(
            "🔍 Analyze Resume",
            variant="primary"
        )

        status = gr.Markdown(
            value="Upload a resume and enter a job description."
        )

        gr.Markdown(
            "## 📊 Analysis Results"
        )

        with gr.Tabs():

            with gr.Tab(
                "📝 Resume Summary"
            ):

                summary_output = gr.Markdown()

            with gr.Tab(
                "🛠️ Skills"
            ):

                skills_output = gr.Markdown()

            with gr.Tab(
                "📊 ATS Analysis"
            ):

                ats_output = gr.Markdown()

            with gr.Tab(
                "🎤 Interview Questions"
            ):

                interview_output = gr.Markdown()

            with gr.Tab(
                "💡 Suggestions"
            ):

                suggestions_output = gr.Markdown()

        analyze_button.click(
            fn=analyze_resume,
            inputs=[
                resume_file,
                job_description
            ],
            outputs=[
                status,
                summary_output,
                skills_output,
                ats_output,
                interview_output,
                suggestions_output
            ]
        )

    return demo   