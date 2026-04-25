"""
Multi-Agent Financial Analysis — Streamlit UI
Combines News, Market Analysis, and Sentiment agents into one interactive app.

Requirements:
    pip install phidata groq duckduckgo-search streamlit python-dotenv

Setup:
    Add GROQ_API_KEY to your .env file.

Run:
    streamlit run 5_multiagent_financial_analysis_app.py
"""

import streamlit as st
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv

load_dotenv()

MODEL_ID = "llama-3.3-70b-versatile"

# News Agent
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

# Market Analysis Agent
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

# Sentiment Analysis Agent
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

# Streamlit UI
st.set_page_config(page_title="📊 Financial Analysis", layout="wide")
st.title("📊 Multi-Agent Financial Analysis")

company = st.text_input("Enter a company or ticker (e.g., Tesla, NVDA):")

if st.button("Run Analysis") and company:
    with st.spinner("Fetching latest financial news..."):
        news_response = news_agent.run(
            f"Find and summarize the latest financial news about {company}."
        )
        st.subheader("📰 Latest News")
        st.markdown(news_response.content if hasattr(news_response, "content") else str(news_response))

    with st.spinner("Analyzing market trends..."):
        market_response = market_analysis_agent.run(
            f"Analyze stock trends for {company} based on recent news."
        )
        st.subheader("📈 Market Analysis")
        st.markdown(market_response.content if hasattr(market_response, "content") else str(market_response))

    with st.spinner("Performing sentiment analysis..."):
        sentiment_response = sentiment_analysis_agent.run(
            f"Analyze the sentiment of recent financial news about {company}."
        )
        st.subheader("🧠 Sentiment Analysis")
        st.markdown(sentiment_response.content if hasattr(sentiment_response, "content") else str(sentiment_response))
