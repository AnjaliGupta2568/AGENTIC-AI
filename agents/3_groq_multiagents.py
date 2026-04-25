"""
Groq Multi-Agent with YFinance Tools
Compares analyst recommendations and fundamentals for two stock tickers.

Requirements:
    pip install phidata groq yfinance python-dotenv

Setup:
    Add GROQ_API_KEY to your .env file.
"""

from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()

COMPANY_SYMBOLS = {
    "Phidata": "MSFT",
    "Infosys": "INFY",
    "Tesla": "TSLA",
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "Google": "GOOGL",
}


def get_company_symbol(company: str) -> str:
    """Return the stock ticker symbol for a given company name.

    Args:
        company: The name of the company.

    Returns:
        The ticker symbol, or 'Unknown' if not found.
    """
    return COMPANY_SYMBOLS.get(company, "Unknown")


agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True),
        get_company_symbol,
    ],
    instructions=[
        "Use tables to display data.",
        "Use the get_company_symbol tool to resolve company names to ticker symbols.",
    ],
    show_tool_calls=True,
    markdown=True,
)

agent.print_response(
    "Summarize and compare analyst recommendations and fundamentals for TSLA and Phidata. Show in tables.",
    stream=True,
)
