import fitz
import re
import os

PDF_PATH = "pdf/book.pdf"
CHUNK_FILE = "data/chunks.txt"


def process_pdf():

    # if chunks already exist skip extraction
    if os.path.exists(CHUNK_FILE):

        with open(CHUNK_FILE, "r", encoding="utf-8") as f:

            raw_text = f.read()

        chunks = raw_text.split("--- Chunk")

        chunks = [c.strip() for c in chunks if c.strip()]

        print("Chunks already exist. Using cached chunks.")

        return chunks


    doc = fitz.open(PDF_PATH)

    text = ""

    for page in doc:

        text += page.get_text()


    text = re.sub(r"\n?\s*\d+\s*\n?", "\n", text)

    text = re.sub(r"\b\d+(\.\d+)*\b", "", text)

    text = re.sub(r"\n+", "\n", text)

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"[^\w\s.,;:?!()-]", "", text)

    text = text.strip()


    sentences = re.split(r'(?<=[.!?]) +', text)

    chunk_size = 800
    overlap = 100

    chunks = []

    current_chunk = ""

    for sentence in sentences:

        if len(current_chunk) + len(sentence) < chunk_size:

            current_chunk += " " + sentence

        else:

            chunks.append(current_chunk.strip())

            current_chunk = current_chunk[-overlap:] + " " + sentence


    if current_chunk:
        chunks.append(current_chunk.strip())


    with open(CHUNK_FILE, "w", encoding="utf-8") as f:

        for i, chunk in enumerate(chunks):

            f.write(f"\n--- Chunk {i+1} ---\n")

            f.write(chunk)


    print("PDF processed and chunks saved.")

    return chunks