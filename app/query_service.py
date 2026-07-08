from app.router import route_question
from app.llm_service import generate_answer

def process_query(question: str):

    analytics_result = route_question(question)

    answer = generate_answer(
        question=question,
        result=analytics_result
    )

    return {
        "question": question,
        "analytics": analytics_result,
        "answer": answer
    }