"""
Multi-Agent Financial Analysis Pipeline
Three specialized agents work in sequence:
  1. News Agent     — fetches latest financial news via DuckDuckGo
  2. Market Agent   — analyzes stock trends from the news
  3. Sentiment Agent— determines positive/negative/neutral sentiment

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

MODEL_ID = "llama-3.3-70b-versatile"

# News Agent: fetches latest financial news
news_agent = Agent(
    name="News Agent",
    model=Groq(id=MODEL_ID),
    tools=[DuckDuckGo()],
    instructions=[
        "Search for the latest financial news about the given company.",
        "Summarize the top news articles.",
        "Provide key insights in markdown format.",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Market Analysis Agent: identifies stock trends
market_analysis_agent = Agent(
    name="Market Analysis Agent",
    model=Groq(id=MODEL_ID),
    instructions=[
        "Analyze recent stock trends based on financial news data.",
        "Identify key stock movements and patterns.",
        "Provide insights on market fluctuations.",
    ],
    markdown=True,
)

# Sentiment Analysis Agent: classifies news sentiment
sentiment_analysis_agent = Agent(
    name="Sentiment Analysis Agent",
    model=Groq(id=MODEL_ID),
    instructions=[
        "Perform sentiment analysis on the latest financial news.",
        "Determine whether the sentiment is positive, negative, or neutral.",
        "Provide a brief sentiment summary.",
    ],
    markdown=True,
)

if __name__ == "__main__":
    try:
        print("\n🔹 Fetching Financial News...")
        news_agent.print_response(
            "Find and summarize the latest financial news about Tesla and NVIDIA.",
            stream=True,
        )

        print("\n🔹 Performing Market Analysis...")
        market_analysis_agent.print_response(
            "Analyze stock trends based on the news provided above.",
            stream=True,
        )

        print("\n🔹 Performing Sentiment Analysis...")
        sentiment_analysis_agent.print_response(
            "Analyze the sentiment of the news provided above.",
            stream=True,
        )

    except Exception as e:
        print(f"❌ Error: {e}")
