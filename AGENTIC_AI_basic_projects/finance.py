from agno.agent import Agent

from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv

load_dotenv()


def build_agent():
    return Agent(
        model=Groq(id='openai/gpt-oss-120b'),
        tools=[YFinanceTools(), DuckDuckGoTools()],
        markdown=True,
        add_datetime_to_context=True,
        description="This agent is designed to provide financial information and assistance using the Groq model and YFinance tools that research stock prices, analyst recommendations, and market trends.",
        instructions="Format your responses in markdown and use tables to display data where possible. Use the YFinance and DuckDuckGo tools to fetch relevant data when necessary.",
        #debug=True # this debug mode shows the process of how the agent is reasoning and using tools to answer questions. It can be helpful for understanding the agent's decision-making process and for troubleshooting any issues that arise during its operation.
    )
    
    
agent = build_agent()

agent.print_response("Can you provide the latest stock price and analyst recommendations for NVDA?")