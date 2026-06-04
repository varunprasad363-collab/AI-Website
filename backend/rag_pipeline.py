from openai import OpenAI
from backend.vector2 import search_chunks

client = OpenAI(
    api_key="YOUR_API_KEY_HERE"
)


def ask_question(question):

    chunks = search_chunks(question)

    context = "\n".join(chunks)

    prompt = f"""

You are an AI assistant answering questions using a document.

Use the context below to answer the question.

Instructions:
- Provide a clear explanation.
- Write 4 to 6 sentences if possible.
- Explain the concept in simple terms.
- Only use information from the context.

If the answer does not exist in the document respond with:
NOT FOUND IN DOCUMENT

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(

        model="gpt-3.5-turbo",

        messages=[
            {"role": "system", "content": "You answer questions using document context."},
            {"role": "user", "content": prompt}
        ],

        temperature=0.2
    )

    return response.choices[0].message.content