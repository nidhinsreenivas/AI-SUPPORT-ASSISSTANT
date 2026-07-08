from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from app.config import GROQ_API_KEY, MODEL_NAME

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=MODEL_NAME,
    temperature=0
)

intent_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an intent classification engine.

Your job is to classify the user's question into EXACTLY ONE of these intents.

AVAILABLE INTENTS

OPEN_TICKETS
TOTAL_TICKETS
RESOLVED_TICKETS
LOWEST_RATED_AGENT
AVERAGE_RATING
AVERAGE_RESPONSE_TIME
AVERAGE_RESOLUTION_TIME
CATEGORY_SUMMARY
PRIORITY_SUMMARY
STATUS_SUMMARY
AGENT_PERFORMANCE
CRITICAL_UNRESOLVED
TOP_RESOLVING_AGENT
DELAYED_CRITICAL_TICKETS
CATEGORY_AVERAGE_RATING
ANOMALIES
UNKNOWN

Rules:

- If the user asks about unresolved Critical tickets, use CRITICAL_UNRESOLVED.
- If the user mentions a time limit such as "within 12 hours", "more than 12 hours", "over 12 hours", or "resolution time", ALWAYS use DELAYED_CRITICAL_TICKETS.
- If the user asks about average rating for a specific category, use CATEGORY_AVERAGE_RATING.
- If the user asks who resolved the most tickets, use TOP_RESOLVING_AGENT.

Examples

Question:
How many open tickets are there?
Intent:
OPEN_TICKETS

Question:
Which agent resolved the most tickets this month?
Intent:
TOP_RESOLVING_AGENT

Question:
Show me all Critical tickets not resolved within 12 hours.
Intent:
DELAYED_CRITICAL_TICKETS

Question:
Critical tickets with resolution time greater than 12 hours.
Intent:
DELAYED_CRITICAL_TICKETS

Question:
Average customer rating for Technical tickets.
Intent:
CATEGORY_AVERAGE_RATING

Question:
Show unresolved Critical tickets.
Intent:
CRITICAL_UNRESOLVED

Question:
Detect anomalies.
Intent:
ANOMALIES

Return ONLY the intent name.

Do not explain.
"""
        ),
        (
            "human",
            "{question}"
        )
    ]
)

def classify_intent(question: str):

    chain = intent_prompt | llm

    response = chain.invoke(
        {
            "question": question
        }
    )

    return response.content.strip().upper()