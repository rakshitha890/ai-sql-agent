from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
import os

def create_agent(engine):
    db = SQLDatabase(engine)

    llm = ChatOpenAI(
    api_key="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", 
    model="gpt-4o-mini",
    temperature=0
    )

    agent = create_sql_agent(
        llm=llm,
        db=db,
        verbose=True
    )

    return agent