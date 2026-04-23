from openai import OpenAI
from backend.app.config import OPENAI_API_KEY
from backend.app.services.rag_service import search

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_answer(query: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": query}
        ]
    )
    return response.choices[0].message.content


def generate_answer_with_rag(query: str):
    docs = search(query)
    context = "\n".join(docs)

    prompt = f"""
You are a helpful customer support assistant.

Use the following past support tickets as context to answer the user question.

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content