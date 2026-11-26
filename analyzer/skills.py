from prompts.prompts import SKILLS_PROMPT


def extract_skills(llm, context):

    prompt = SKILLS_PROMPT.invoke({
        "context": context
    })

    response = llm.invoke(prompt)

    return response.content