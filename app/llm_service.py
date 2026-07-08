from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from app.config import GROQ_API_KEY, MODEL_NAME
from prompts.system_prompt import SYSTEM_PROMPT

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=MODEL_NAME,
    temperature=0
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            """
Question:
{question}

Analytics Result:
{result}

Generate a professional response.
"""
        )
    ]
)

def generate_answer(question: str, result):

    chain = prompt | llm

    response = chain.invoke(
        {
            "question": question,
            "result": result
        }
    )

    return response.content