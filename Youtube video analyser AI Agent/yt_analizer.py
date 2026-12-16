from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools
from dotenv import load_dotenv

load_dotenv()

def youtube_agent():
    return Agent(
        model=Groq(id='openai/gpt-oss-120b'),
        tools=[YouTubeTools()],
        markdown=True,
        add_datetime_to_context=True,
        description="This agent is designed to analyze YouTube videos, summarize content, extract key insights, and provide timestamps for major sections.",
        instructions="Format your responses in markdown and use tables to display data where possible. Use the YouTube tools to fetch relevant data when necessary.",
    )

if __name__ == "__main__":
    video_url = "https://youtu.be/op2HkPcTNFs?si=Py3DEadwqomNLgrP"
    youtube_agent.print_response(
        f"Summarize this video, extract key insights, and list major sections with timestamps: {video_url}",
        stream=True
    )