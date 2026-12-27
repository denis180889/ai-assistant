import sys

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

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

chain = prompt | llm

@tool
def get_context(question: str) -> str:
    """Search Acme Corp HR and finance policies for text relevant to the question."""
    return "\n\n".join(chunk.content for chunk, distance in search(question))

def ask(question):
    if "agent" in sys.argv:
        agent = create_agent(llm, tools=[get_context], system_prompt=SYSTEM_PROMPT)
        result = agent.invoke({"messages": [{"role": "user", "content": question}]})
        return result["messages"][-1].text
    else:
        context = "\n\n".join(chunk.content for chunk, distance in search(question))
        return chain.invoke({"context": context, "question": question}).text

if __name__ == "__main__":
    print(f"Kate: {GREETING}")
    print("Kate:", ask(input("You: ")))


