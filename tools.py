from dotenv import load_dotenv
from crewai.tools import tool
import requests
import os

load_dotenv()

from dotenv import load_dotenv
from crewai.tools import tool
import requests
import os

load_dotenv()

@tool("Search the internet")
def search_tool(query: str) -> str:
    """
    This tool searches the internet using Serper API
    and returns the top 5 results in text format.
    """

    if not os.getenv("SERPER_API_KEY"):
        return "Search unavailable. No API key found."

    url = "https://google.serper.dev/search"

    payload = {"q": query}

    headers = {
        "X-API-KEY": os.getenv("SERPER_API_KEY"),
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    data = response.json()

    results = data.get("organic", [])

    output = ""

    for r in results[:5]:
        title = r.get("title", "")
        snippet = r.get("snippet", "")
        output += f"{title}\n{snippet}\n\n"

    return output if output else "No search results found."

    if not os.getenv("SERPER_API_KEY"):
        return "Search unavailable. No API key found."

    url = "https://google.serper.dev/search"

    payload = {"q": query}

    headers = {
        "X-API-KEY": os.getenv("SERPER_API_KEY"),
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    data = response.json()

    results = data.get("organic", [])

    output = ""

    for r in results[:5]:
        title = r.get("title", "")
        snippet = r.get("snippet", "")
        output += f"{title}\n{snippet}\n\n"

    return output if output else "No search results found."