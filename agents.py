from crewai import Agent, LLM
from tools import search_tool
import os

mistral_llm = LLM(
    model="mistral/mistral-large-latest",
    api_key=os.getenv("MISTRAL_API_KEY"),
    temperature=0.5
)

reporting_analyst = Agent(
    role="Reporting Analyst",
    goal="Create detailed reports",
    backstory="Expert in writing business reports",
    llm=mistral_llm,
    verbose=True
)

market_research_analyst = Agent(
    role="Market Research Analyst",
    goal="Analyze market trends",
    backstory="Expert in researching markets",
    llm=mistral_llm,
    tools=[search_tool],
    verbose=True
)

financial_analyst = Agent(
    role="Financial Analyst",
    goal="Analyze financial performance",
    backstory="Expert in financial analysis",
    llm=mistral_llm,
    verbose=True
)

product_price_analyst = Agent(
    role="Product Price Analyst",
    goal="Compare product prices",
    backstory="Expert in product pricing",
    llm=mistral_llm,
    tools=[search_tool],
    verbose=True
)