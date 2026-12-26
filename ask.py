from embeddings import client
from search import search

CHAT_MODEL = "gemini-3.5-flash-lite"

PROMPT = """Answer the question using only the context below.
Name the source file you used. Answer in the language of the question.
If the context does not contain the answer, say you don't know.

Context:
{context}

Question: {question}"""


def ask(question):
    context = "\n\n".join(
        f"[{chunk.source}, page {chunk.page}]\n{chunk.content}"
        for chunk, distance in search(question)
    )
    response = client.models.generate_content(
        model=CHAT_MODEL,
        contents=PROMPT.format(context=context, question=question),
    )
    return response.text


if __name__ == "__main__":
    print(ask(input("Question: ")))
