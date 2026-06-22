import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_web(query: str):

    results = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    context = ""

    for item in results["results"]:

        title = item.get("title", "")
        content = item.get("content", "")
        url = item.get("url", "")

        context += f"""
Title: {title}
URL: {url}
Content: {content}

"""

    return context, results["results"]