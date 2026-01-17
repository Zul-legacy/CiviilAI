import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, Tool, AgentType
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

load_dotenv()

## LLM Setup
llm = ChatGoogleGenerativeAI( model="gemini-flash-latest",
                             google_api_key=os.getenv("GOOGLE_API_KEY"),)

## Initialize Agent,
agent = initialize_agent(
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION, # a REASON + ACT agent
    Verbose=True,
)
while True:
    query = input("Enter your message: ")
    if query == "exit":
        break
    response = agent.invoke(query)
    print(f"agent: {response}")
