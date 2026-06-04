import fitz
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY_HERE"
)

PDF_PATH = "pdf/book.pdf"


def generate_pdf_summary():

    doc = fitz.open(PDF_PATH)

    text = ""

    for page in doc:
        text += page.get_text()

    text = text[:4000]

    prompt = f"""
Summarize this document in 8 lines:

{text}
"""

    response = client.chat.completions.create(

        model="gpt-3.5-turbo",

        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content