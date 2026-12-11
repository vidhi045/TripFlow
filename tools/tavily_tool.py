from tavily import TavilyClient
import os
import re
from dotenv import load_dotenv

load_dotenv()


# https://www.tavily.com/ 
# Signup and login, On dashboard- > under api keys you will see the default key.
# Use that or click on + to create new one. Then save it in .env file

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

# test it
#################################
# response = client.search(
    # query="Best hotels in Dubai"
# )

# print(response)

####################################



def tavily_search(query):
    response = client.search(
        query=query,
        max_results=5
    )

    results = []
    seen_titles = set()
    seen_urls = set()

    for r in response["results"]:
        title   = r.get("title", "Unknown")
        url     = r.get("url", "")
        snippet = r.get("content", "").strip()
        normalized_title = re.sub(r"\s+", " ", re.sub(
            r"[^\w\s]", " ", re.sub(r"^(?:the\s+)?hotel\s+", "", title.casefold())
        )).strip()
        normalized_url = url.strip().rstrip("/").casefold()

        if (normalized_title and normalized_title in seen_titles) or (
            normalized_url and normalized_url in seen_urls
        ):
            continue
        if normalized_title:
            seen_titles.add(normalized_title)
        if normalized_url:
            seen_urls.add(normalized_url)

        # Keep only the first 300 characters to avoid wall-of-text
        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(f"{len(results) + 1}. **{title}**\n   {url}\n   {snippet}")

    return "\n\n".join(results)
    
    
    