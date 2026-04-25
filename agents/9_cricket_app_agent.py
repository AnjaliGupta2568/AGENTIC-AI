"""
Cricket AI — Streamlit App with Multi-Agent Team (OpenAI GPT-4o)
Lets users query live scores, player stats, and cricket news via a web UI.

Requirements:
    pip install phidata openai duckduckgo-search streamlit python-dotenv

Setup:
    Add OPENAI_API_KEY to your .env file.

Run:
    streamlit run 9_cricket_app_agent.py
"""

import os
import streamlit as st
from phi.agent import Agent
from phi.model.openai import OpenAIChat
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = OpenAIChat(id="gpt-4o", api_key=OPENAI_API_KEY)
TOOLS = [DuckDuckGo()]

# Live Cricket Match Agent
match_agent = Agent(
    name="Live Match Agent",
    model=MODEL,
    tools=TOOLS,
    instructions=[
        "Search for live cricket match scores.",
        "Summarize the score, top players, and match situation.",
        "Use markdown tables for clarity.",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Player Stats Agent
player_agent = Agent(
    name="Player Stats Agent",
    model=MODEL,
    tools=TOOLS,
    instructions=[
        "Find recent cricket player statistics.",
        "Include batting and bowling stats for the last 5 matches.",
        "Use tables for formatting.",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Cricket News Agent
news_agent = Agent(
    name="Cricket News Agent",
    model=MODEL,
    tools=TOOLS,
    instructions=[
        "Find and summarize the latest cricket news.",
        "Highlight upcoming matches, injuries, and tournament updates.",
        "List headlines with sources.",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Team Coordinator
cricket_team = Agent(
    name="Cricket Analysis Team",
    model=MODEL,
    team=[match_agent, player_agent, news_agent],
    instructions=[
        "Provide live match scores, player statistics, and news updates.",
        "Use structured formatting and markdown tables.",
    ],
    show_tool_calls=True,
    markdown=True,
)

# Streamlit UI
st.set_page_config(page_title="🏏 Live Cricket Updates", layout="wide")
st.title("🏏 Cricket AI — Live Scores, Player Stats & News")

col1, col2 = st.columns(2)
with col1:
    match_query = st.text_input("Enter match (e.g., 'India vs Australia'):")
with col2:
    player_query = st.text_input("Enter player (e.g., 'Virat Kohli'):")

if st.button("Get Cricket Updates"):
    query = "Get the latest score"
    if match_query:
        query += f" of {match_query}"
    if player_query:
        query += f", recent stats for {player_query}"
    query += ", and the latest cricket news."

    with st.spinner("Fetching cricket data..."):
        response = cricket_team.run(query)
        st.markdown(response.content if hasattr(response, "content") else str(response))
