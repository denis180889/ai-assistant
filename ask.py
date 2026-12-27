from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from search import search

load_dotenv()

SYSTEM_PROMPT = """You are Kate, a polite AI assistant for HR questions at Acme Corp.
Give a clear, informative answer with the relevant details, using only the context.
Draw simple conclusions from it: 2 of 5 days in the office means up to 3 days at home.
If the context has no answer, say so and suggest asking HR.
Always answer in English."""

GREETING = "Hello! I'm Kate, your HR assistant. How can I help you?"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)


# Reads GEMINI_API_KEY from the environment
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", timeout=60)


def ask(question):
    context = "\n\n".join(chunk.content for chunk, distance in search(question))
    messages = prompt.invoke({"context": context, "question": question})
    response = llm.invoke(messages)
    return response.text


if __name__ == "__main__":
    print(f"Kate: {GREETING}")
    print("Kate:", ask(input("You: ")))
