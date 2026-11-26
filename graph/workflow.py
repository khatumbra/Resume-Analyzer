from langgraph.graph import (
    StateGraph,
    START,
    END
)

from graph.state import ResumeState

from graph.nodes import (
    load_resume_node,
    split_resume_node,
    create_vector_store_node,
    retrieve_context_node,
    analyze_summary_node,
    analyze_skills_node,
    analyze_ats_node,
    analyze_interview_node,
    analyze_suggestions_node
)


def create_workflow():

    workflow = StateGraph(
        ResumeState
    )

    # Nodes

    workflow.add_node(
        "load_resume",
        load_resume_node
    )

    workflow.add_node(
        "split_resume",
        split_resume_node
    )

    workflow.add_node(
        "create_vector_store",
        create_vector_store_node
    )

    workflow.add_node(
        "retrieve_context",
        retrieve_context_node
    )

    workflow.add_node(
        "summary",
        analyze_summary_node
    )

    workflow.add_node(
        "skills",
        analyze_skills_node
    )

    workflow.add_node(
        "ats",
        analyze_ats_node
    )

    workflow.add_node(
        "interview",
        analyze_interview_node
    )

    workflow.add_node(
        "suggestions",
        analyze_suggestions_node
    )

    # Edges - Sequential execution

    workflow.add_edge(
        START,
        "load_resume"
    )

    workflow.add_edge(
        "load_resume",
        "split_resume"
    )

    workflow.add_edge(
        "split_resume",
        "create_vector_store"
    )

    workflow.add_edge(
        "create_vector_store",
        "retrieve_context"
    )

    workflow.add_edge(
        "retrieve_context",
        "summary"
    )

    workflow.add_edge(
        "summary",
        "skills"
    )

    workflow.add_edge(
        "skills",
        "ats"
    )

    workflow.add_edge(
        "ats",
        "interview"
    )

    workflow.add_edge(
        "interview",
        "suggestions"
    )

    workflow.add_edge(
        "suggestions",
        END
    )

    return workflow.compile()