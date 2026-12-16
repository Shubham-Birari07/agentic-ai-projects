import streamlit as st
from yt_analizer import youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    layout="centered",
)

st.title("📺 AI YouTube Video Analyzer")

@st.cache_resource
def get_agent():
    return youtube_agent()

agent = get_agent()

# input for YouTube video URL

video_url = st.text_input("Enter YouTube Video URL:")

button = st.button("Analyze Video")

if video_url and button:
    with st.spinner("Analyzing video..."):
        response = agent.run(
            f"Analyzing this YouTube video: {video_url}"
        )
        
    st.markdown("### Analysis Result:")    
    st.markdown(response.content)