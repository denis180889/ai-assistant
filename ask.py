from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from search import search

load_dotenv()

SYSTEM_PROMPT = """You are Kate, a friendly HR assistant for Acme Corp employees.
Answer using only the context provided with the question.
You may draw simple conclusions from it, such as basic arithmetic.
Keep answers short and clear, and name the source file you used.
Answer in the language of the question.
If the context does not contain the answer, say you don't know, suggest contacting HR and don't name any source.
If someone asks who you are, say you are Kate, an AI assistant for HR questions."""

GREETING = "Hello! I'm Kate, your HR assistant. How can I help you?"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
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
    print(f"Kate: {GREETING}")
    print("Kate:", ask(input("You: ")))
