import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def web_search(query, k=5):

    resp = client.search(query=query, max_results=k)

    return resp["results"]
