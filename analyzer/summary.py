from prompts.prompts import SUMMARY_PROMPT


def generate_summary(llm, context):

    prompt = SUMMARY_PROMPT.invoke({
        "context": context
    })

    response = llm.invoke(prompt)

    return response.content