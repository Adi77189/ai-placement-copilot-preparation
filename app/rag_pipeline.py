# Retrieval + LLM
from openai import OpenAI
import os
from dotenv import load_dotenv
from app.vector_store import retrieve_chunks

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_answer(query: str):
    relevant_chunks = retrieve_chunks(query)

    context = "\n".join(relevant_chunks)

    prompt = f"""
You are an AI Interview Preparation Assistant.

Answer strictly from the provided context.
If answer is not present, say "I don't know."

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