from prompts.prompts import INTERVIEW_PROMPT


def generate_interview_questions(llm, context):

    prompt = INTERVIEW_PROMPT.invoke({
        "context": context
    })

    response = llm.invoke(prompt)

    return response.content