from agno.agent import Agent

from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq
from agno.team import Team

from dotenv import load_dotenv

load_dotenv()

eng_agent = Agent(name="English Agent", role="You answers questions in English.")
chi_agent = Agent(name="Chinese Agent", role="You answers questions in Chinese.")
hindi_agent = Agent(name="Hindi Agent", role="You answers questions in Hindi.")

team_leader = Team(
    name="Answer & translate Team",
    members=[eng_agent, chi_agent, hindi_agent],
    model=Groq(id='openai/gpt-oss-120b'),
    markdown=True,
    show_members_responses=True,
    instructions="All memeber agents should answer the question in their own language, and then translate their answer into English. The team leader will then summarize all the answers and provide a final response in English.",
)

team_leader.print_response("what is capital of France?")






