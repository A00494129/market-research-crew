import os
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()

def get_search_tool():
    return SerperDevTool(
        api_key=os.getenv("SERPER_API_KEY"),
        n_results=5,
    )