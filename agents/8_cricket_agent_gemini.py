"""
Multi-Agent Cricket Analysis using Google Gemini
Three specialized agents collaborate via a team coordinator:
  - Live Match Agent   — fetches live scores
  - Player Stats Agent — retrieves recent batting/bowling stats
  - Cricket News Agent — summarizes latest cricket news

Requirements:
    pip install phidata google-generativeai duckduckgo-search python-dotenv

Setup:
    Add GOOGLE_API_KEY to your .env file.
"""

import os
from phi.agent import Agent
from phi.model.google import Gemini
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv

load_dotenv()

FAST_MODEL = Gemini(id="gemini-2.0-flash")
PRO_MODEL = Gemini(id="gemini-2.0-flash")
TOOLS = [DuckDuckGo()]

# Live Cricket Match Agent
match_agent = Agent(
    name="Live Match Agent",
    model=FAST_MODEL,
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
    model=FAST_MODEL,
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
    model=PRO_MODEL,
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
    model=PRO_MODEL,
    team=[match_agent, player_agent, news_agent],
    instructions=[
        "Provide live match scores, player statistics, and news updates.",
        "Use structured formatting and markdown tables.",
    ],
    show_tool_calls=True,
    markdown=True,
)

if __name__ == "__main__":
    cricket_team.print_response(
        "Get the latest score of the India vs Australia match, "
        "recent stats for Virat Kohli, and the latest cricket news.",
        stream=True,
    )
