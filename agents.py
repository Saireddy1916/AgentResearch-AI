import os
import json

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

from prompts import (
    PLANNER_PROMPT,
    ANALYST_PROMPT,
    REPORT_PROMPT
)

from tools import (
    search_multiple_queries,
    get_current_date
)


load_dotenv()


# ==========================================
# STRUCTURED OUTPUT MODEL
# ==========================================

class ResearchPlan(BaseModel):

    objective: str

    queries: list[str] = Field(
        min_length=1,
        max_length=5
    )


# ==========================================
# AZURE OPENAI CONNECTION
# ==========================================

def get_client():

    endpoint = os.getenv(
        "AZURE_OPENAI_ENDPOINT", ""
    ).rstrip("/")

    api_key = os.getenv(
        "AZURE_OPENAI_API_KEY"
    )

    deployment = os.getenv(
        "AZURE_OPENAI_DEPLOYMENT"
    )

    if not all([endpoint, api_key, deployment]):

        raise ValueError(
            "Missing Azure OpenAI credentials."
        )

    if not endpoint.endswith("/openai/v1"):

        endpoint += "/openai/v1"

    client = OpenAI(
        api_key=api_key,
        base_url=endpoint + "/",
        timeout=60.0
    )

    return client, deployment


# ==========================================
# COMMON LLM FUNCTION
# ==========================================

def generate_response(
    system_prompt,
    user_prompt,
    json_mode=False
):

    client, deployment = get_client()

    parameters = {
        "model": deployment,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    }

    if json_mode:

        parameters["response_format"] = {
            "type": "json_object"
        }

    response = client.chat.completions.create(
        **parameters
    )

    content = response.choices[0].message.content

    if not content:

        raise ValueError("AI returned an empty response.")

    return content


# ==========================================
# AGENT 1: RESEARCH PLANNER
# ==========================================

def planning_agent(topic):

    if not topic.strip():

        raise ValueError("Research topic is required.")

    user_prompt = json.dumps({
        "research_topic": topic,
        "current_date": get_current_date()
    })

    response = generate_response(
        PLANNER_PROMPT,
        user_prompt,
        json_mode=True
    )

    plan = ResearchPlan.model_validate_json(
        response
    )

    return plan.model_dump()


# ==========================================
# AGENT 2: WEB RESEARCH AGENT
# ==========================================

def research_agent(
    queries,
    max_results=5,
    timelimit=None
):

    results = search_multiple_queries(
        queries,
        max_results=max_results,
        timelimit=timelimit
    )

    if not results:

        raise ValueError(
            "No web search results were found."
        )

    for index, source in enumerate(results, 1):

        source["source_id"] = f"S{index}"

    return results


# ==========================================
# AGENT 3: RESEARCH ANALYST
# ==========================================

def analysis_agent(topic, sources):

    user_prompt = json.dumps({
        "research_topic": topic,
        "sources": sources
    }, ensure_ascii=False)

    analysis = generate_response(
        ANALYST_PROMPT,
        user_prompt
    )

    return analysis


# ==========================================
# AGENT 4: REPORT GENERATION
# ==========================================

def report_agent(topic, analysis, sources):

    user_prompt = json.dumps({
        "research_topic": topic,
        "analysis": analysis,
        "sources": sources,
        "research_date": get_current_date()
    }, ensure_ascii=False)

    report = generate_response(
        REPORT_PROMPT,
        user_prompt
    )

    return report


# ==========================================
# CONNECTION TEST
# ==========================================

if __name__ == "__main__":

    print("\nAgentResearch AI - Connection Test\n")

    response = generate_response(
        "You are a helpful AI assistant.",
        "Reply only with: AgentResearch AI Connected Successfully!"
    )

    print(response)

    print("\nTesting Research Planning Agent\n")

    plan = planning_agent(
        "Latest opportunities for Agentic AI Engineers in India"
    )

    print(json.dumps(plan, indent=4))
    