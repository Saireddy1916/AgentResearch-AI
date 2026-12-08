from ddgs import DDGS
from datetime import datetime
from zoneinfo import ZoneInfo


def get_current_date():

    return datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%Y-%m-%d")


def web_search(query, max_results=5, timelimit=None):

    results = []

    try:

        with DDGS() as search_engine:

            response = search_engine.text(
                query,
                max_results=max_results,
                timelimit=timelimit
            )

            for item in response:

                url = item.get("href", "")

                if not url.startswith(("https://", "http://")):
                    continue

                results.append({
                    "title": item.get("title", ""),
                    "url": url,
                    "description": item.get("body", ""),
                    "query": query,
                    "retrieved_date": get_current_date()
                })

    except Exception as error:

        print(f"Search error: {error}")

    return results


def search_multiple_queries(
    queries,
    max_results=5,
    timelimit=None
):

    all_results = []

    visited_urls = set()

    for query in queries:

        print(f"Searching: {query}")

        results = web_search(
            query,
            max_results=max_results,
            timelimit=timelimit
        )

        for result in results:

            url = result.get("url")

            if url and url not in visited_urls:

                visited_urls.add(url)

                all_results.append(result)

    return all_results


if __name__ == "__main__":

    print("\nAgentResearch AI - Web Search Test\n")

    results = web_search(
        "Agentic AI Engineer fresher jobs India",
        max_results=5,
        timelimit="w"
    )

    for index, result in enumerate(results, 1):

        print(f"\nResult {index}")

        print("Title:", result["title"])

        print("URL:", result["url"])

        print("Description:", result["description"])

    print(f"\nTotal results: {len(results)}")