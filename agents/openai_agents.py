"""
Multi-Agent Financial Analysis using OpenAI GPT-4o
A web agent and a finance agent collaborate to deliver stock analyst
recommendations and the latest news for any given ticker.

Requirements:
    pip install phidata openai duckduckgo-search yfinance python-dotenv

Setup:
    Add OPENAI_API_KEY to your .env file.
"""

import os
from phi.agent import Agent
from phi.model.openai import OpenAIChat
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise EnvironmentError("Missing OPENAI_API_KEY. Add it to your .env file.")

MODEL = OpenAIChat(id="gpt-4o", api_key=OPENAI_API_KEY)

# Web Agent: searches for live news
web_agent = Agent(
    name="Web Agent",
    model=MODEL,
    tools=[DuckDuckGo()],
    instructions=["Always include sources."],
    show_tool_calls=True,
    markdown=True,
)

# Finance Agent: retrieves structured financial data
finance_agent = Agent(
    name="Finance Agent",
    role="Get financial data",
    model=MODEL,
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, company_info=True)],
    instructions=["Use tables to display data."],
    show_tool_calls=True,
    markdown=True,
)

# Agent Team: coordinates both agents
agent_team = Agent(
    model=MODEL,
    team=[web_agent, finance_agent],
    instructions=["Always include sources.", "Use tables to display data."],
    show_tool_calls=True,
    markdown=True,
)

if __name__ == "__main__":
    agent_team.print_response(
        "Summarize analyst recommendations and share the latest news for NVDA.",
        stream=True,
    )
