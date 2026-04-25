"""
Basic Groq Agent using Phidata
Fetches stock information using LLaMA 3.3 70B via Groq.

Requirements:
    pip install phidata groq python-dotenv

Setup:
    Add GROQ_API_KEY to your .env file.
"""

from phi.agent import Agent
from phi.model.groq import Groq
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    markdown=True,
)

agent.print_response("About Nvidia stock")
