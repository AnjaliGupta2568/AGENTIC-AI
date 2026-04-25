"""
Multi-Agent Financial Analysis using Ollama (Open-Source LLMs)
Runs fully locally — no external API keys required.

Three agents powered by Mistral (or any Ollama model):
  - News Agent    — fetches latest stock news
  - Company Agent — retrieves company-level insights
  - Trend Agent   — summarizes broader market trends

Requirements:
    pip install langchain langchain-community duckduckgo-search streamlit

Setup:
    1. Install Ollama: https://ollama.com/download
    2. Pull a model: ollama pull mistral
       (or use llama3: ollama pull llama3)
    3. Start the Ollama server: ollama serve

Run:
    streamlit run 11_ollama_agents_streamlit.py
"""

import streamlit as st
from langchain.agents import initialize_agent, AgentType
from langchain.tools import DuckDuckGoSearchRun
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationBufferMemory

OLLAMA_MODEL = "mistral"  # Change to "llama3" if preferred

# Load open-source LLM via Ollama
llm = ChatOllama(model=OLLAMA_MODEL)

# Shared search tool
search_tool = DuckDuckGoSearchRun()


def make_agent():
    """Create a zero-shot ReAct agent with DuckDuckGo search and memory."""
    return initialize_agent(
        tools=[search_tool],
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        memory=ConversationBufferMemory(),
        verbose=True,
    )


# Streamlit UI
st.set_page_config(page_title="📊 Local Financial Analysis", layout="wide")
st.title("📊 Multi-Agent Financial Analysis (Open-Source LLM via Ollama)")
st.caption(f"Powered by **{OLLAMA_MODEL}** running locally via Ollama")

company = st.text_input("Enter a company name (e.g., Tesla, Microsoft):")

if st.button("Get Insights"):
    if company:
        news_agent = make_agent()
        company_agent = make_agent()
        trend_agent = make_agent()

        with st.spinner("Fetching latest stock market news..."):
            news_response = news_agent.run(f"Find the latest financial news about {company}.")
        st.subheader("📰 Latest Stock Market News")
        st.markdown(news_response)

        with st.spinner("Fetching company insights..."):
            company_response = company_agent.run(
                f"Provide key insights about {company}, including CEO, industry, and recent revenue."
            )
        st.subheader(f"🏢 Insights on {company}")
        st.markdown(company_response)

        with st.spinner("Analyzing market trends..."):
            trend_response = trend_agent.run(
                "Summarize key stock market trends affecting major technology companies."
            )
        st.subheader("📈 Market Trend Analysis")
        st.markdown(trend_response)
    else:
        st.warning("Please enter a company name.")
