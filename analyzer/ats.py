from prompts.prompts import ATS_PROMPT


def analyze_ats(
    llm,
    context,
    job_description
):

    prompt = ATS_PROMPT.invoke({
        "context": context,
        "job_description": job_description
    })

    response = llm.invoke(prompt)

    return response.content