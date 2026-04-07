import os
from dotenv import load_dotenv
from tavily import TavilyClient


load_dotenv()


def research_topic(topic: str, num_results: int = 5) -> str:
    """
    Search the web for facts about a topic.

    Returns a plain string of numbered findings.
    Why a string? Because it goes directly into a PromptTemplate
    as {context}. The LLM needs text, not a Python list.

    Example return:
      FINDING 1: AI reduces diagnostic errors by 40%
      Source: Nature Medicine
      URL: https://...

      FINDING 2: ...
    """
    try:
        client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

        response = client.search(
            query=f"{topic} statistics facts 2025 2026",
            search_depth="basic",
            max_results=num_results,
        )

        result = response.get("results", [])

        if not result:
            print("No results found")
            return f"No result found for {topic}"

        findings = []
        for i, r in enumerate(result, 1):
            title = r.get("title", "No title")
            content = r.get("content", "")[:400]
            url = r.get("url", "")
            findings.append(f"FINDINGS {i} (Source: {title}\n{content}\nURL: {url})")

        formatted = "\n\n".join(findings)
        print(f"Research: {len(findings)} findings for '{topic}'")
        return formatted

    except Exception as e:
        print(f"Research failed: {e}. Continuing without web context.")
        return f"Web research unavailable. Write about '{topic}' using your general knowledge."
