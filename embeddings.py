from dotenv import load_dotenv
from google import genai
from google.genai import types

from models import EMBEDDING_DIM

load_dotenv()

MODEL = "gemini-embedding-2"
client = genai.Client()


def embed(text):
    result = client.models.embed_content(
        model=MODEL,
        contents=text,
        config=types.EmbedContentConfig(output_dimensionality=EMBEDDING_DIM),
    )
    return result.embeddings[0].values


def embed_document(title, text):
    return embed(f"title: {title} | text: {text}")


def embed_question(question):
    return embed(f"task: search result | query: {question}")


def similarity(a, b):
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    question = embed_question("How many days off do I get?")
    vacation = embed_document("Vacation Policy", "New employees get 24 vacation days.")
    travel = embed_document("Travel Policy", "Flights under 6 hours are economy class.")

    print("Numbers per embedding:", len(question))
    print("Vacation:", round(similarity(question, vacation), 3))
    print("Travel:  ", round(similarity(question, travel), 3))
