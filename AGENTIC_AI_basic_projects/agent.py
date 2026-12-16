from agno.agent import Agent

from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq

from dotenv import load_dotenv

load_dotenv()

# def build_agent():
#     return Agent(
#         model=OpenAIResponses(id='gpt-6-luna'),
#         markdown=True,
#         instructions="You are a helpful and expert travel agent."
#     )
    
def build_agent():
    return Agent(
        model=Groq(id='openai/gpt-oss-120b'),
        markdown=True,
        instructions="You are a helpful and expert travel agent.",
        add_datetime_to_context=True 
    )
    
    
agent = build_agent()

agent.print_response("Can I buy airsoft gun from usa and bring to india by plane?")
