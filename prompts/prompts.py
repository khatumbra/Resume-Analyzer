from langchain_core.prompts import PromptTemplate

SUMMARY_PROMPT = PromptTemplate.from_template("""You are an expert resume analyzer.

Analyze the resume below and write a concise professional summary.

Resume:
{context}

Write a professional summary in 4-5 sentences. Focus on the most impressive achievements, skills, and experience. Do not invent information.

Summary:""")


SKILLS_PROMPT = PromptTemplate.from_template("""You are an expert resume analyzer. Extract skills from the resume below.

Resume:
{context}

Output ONLY in this exact format:

Technical Skills:
- skill1
- skill2
- skill3

Soft Skills:
- skill1
- skill2
- skill3

Rules:
- Only list skills explicitly mentioned in the resume
- Keep each skill to 1-3 words
- No duplicates or synonyms

Skills:""")


ATS_PROMPT = PromptTemplate.from_template("""You are an expert ATS resume evaluator.

Compare the resume against the job description.

Resume:
{context}

Job Description:
{job_description}

Provide analysis in this exact format:

ATS Score: X/100

Match Summary:
- Brief explanation of match quality

Matching Skills:
- skill1
- skill2

Missing or Weak Keywords:
- keyword1
- keyword2

Strengths:
- strength1
- strength2

Weaknesses:
- weakness1
- weakness2

Suggestions:
- suggestion1
- suggestion2

Rules:
- Only use information from the resume
- Be professional and concise

ATS Analysis:""")


INTERVIEW_PROMPT = PromptTemplate.from_template("""You are a professional technical interviewer.

Generate exactly 10 interview questions based ONLY on the resume below.

Resume:
{context}

Rules:
1. Exactly 10 questions, numbered 1-10
2. Each question tests a different skill/project/experience from the resume
3. No invented technologies or experiences
4. Mix of technical and behavioral questions
5. Stop after question 10

Interview Questions:""")


SUGGESTION_PROMPT = PromptTemplate.from_template("""You are a professional resume expert.

Analyze the resume below and give actionable improvement suggestions.

Resume:
{context}

Provide suggestions as a bulleted list covering:
- Professional summary improvements
- Skills presentation
- Project descriptions with action verbs
- Quantifiable achievements
- ATS keyword optimization
- Formatting and readability

Rules:
- Do not invent information
- Clear, actionable bullets only

Suggestions:""")