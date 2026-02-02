import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

resp = client.search(
    query="What is a muscle spindle?",
    max_results=3
)

print(resp)
