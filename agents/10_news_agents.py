"""
Financial News Agent using Groq + DuckDuckGo
Fetches and summarizes the latest financial news for given companies.

Requirements:
    pip install phidata groq duckduckgo-search python-dotenv

Setup:
    Add GROQ_API_KEY to your .env file.
"""

from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv

load_dotenv()

news_agent = Agent(
    name="News Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo()],
    instructions=[
        "Search for the latest financial news about the given company.",
        "Summarize the top news articles.",
        "Provide key insights in markdown format for readability.",
    ],
    show_tool_calls=True,
    markdown=True,
)

if __name__ == "__main__":
    news_agent.print_response(
        "Find and summarize the latest financial news about Tesla and NVIDIA.",
        stream=True,
    )
