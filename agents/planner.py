import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)

def planner_agent(user_query):
    prompt = f"""
    You are a planner agent.
    Break the user query into clear steps.
    Return only a Python list of tasks.

    User query: {user_query}
    """

    response = llm.invoke(prompt)
    return response.content
