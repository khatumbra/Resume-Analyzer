from prompts.prompts import SUGGESTION_PROMPT


def generate_suggestions(llm, context):

    prompt = SUGGESTION_PROMPT.invoke({
        "context": context
    })

    response = llm.invoke(prompt)

    return response.content