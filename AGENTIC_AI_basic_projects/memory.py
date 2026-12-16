from agno.agent import Agent

from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

from dotenv import load_dotenv

load_dotenv()

db = SqliteDb(db_file="agno.db")
db.clear_memories()

def build_agent():
    return Agent(
        db=db,
        model=Groq(id='openai/gpt-oss-120b'),
        markdown=True,
        instructions="You are a helpful and expert travel agent.",
        add_datetime_to_context=True ,
        add_history_to_context=True
    )
    
    
agent = build_agent()

user_id= "rahul@gmail.com"

agent.print_response("Is going north korea safe for tourists?", user_id=user_id)
agent.print_response("best time to visit is", user_id=user_id)

memories = agent.get_user_memories(user_id=user_id)

print("Memories for user_id:", user_id)
pprint(memories)