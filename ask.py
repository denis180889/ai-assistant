from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from search import search

load_dotenv()

prompt = ChatPromptTemplate.from_template(
    """Answer the question using only the context below.
Name the source file you used. Answer in the language of the question.
If the context does not contain the answer, say you don't know.

Context:
{context}

Question: {question}"""
)

# Reads GEMINI_API_KEY from the environment
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", timeout=60)

chain = prompt | llm


def ask(question):
    context = "\n\n".join(
        f"[{chunk.source}, page {chunk.page}]\n{chunk.content}"
        for chunk, distance in search(question)
    )
    return chain.invoke({"context": context, "question": question}).text


if __name__ == "__main__":
    print(ask(input("Question: ")))
