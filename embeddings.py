from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from models import EMBEDDING_DIM

load_dotenv()

# Reads GEMINI_API_KEY from the environment
embedder = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    output_dimensionality=EMBEDDING_DIM,
)


# This model expects the task as a text prefix, so we add it ourselves
def embed_documents(documents):
    """Embed a list of (title, text) pairs, many per request."""
    return embedder.embed_documents(
        [f"title: {title} | text: {text}" for title, text in documents]
    )


def embed_question(question):
    return embedder.embed_query(f"task: search result | query: {question}")


def similarity(a, b):
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    question = embed_question("How many days off do I get?")
    vacation, travel = embed_documents(
        [
            ("Vacation Policy", "New employees get 24 vacation days."),
            ("Travel Policy", "Flights under 6 hours are economy class."),
        ]
    )

    print("Numbers per embedding:", len(question))
    print("Vacation:", round(similarity(question, vacation), 3))
    print("Travel:  ", round(similarity(question, travel), 3))
