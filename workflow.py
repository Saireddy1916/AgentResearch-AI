import json

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agents import (
    planning_agent,
    research_agent,
    analysis_agent,
    report_agent
)


# ==========================================
# SHARED AGENT STATE
# ==========================================

class ResearchState(TypedDict, total=False):

    topic: str
    objective: str
    queries: list[str]
    sources: list[dict]
    analysis: str
    report: str

    max_results: int
    timelimit: str | None

    status: str
    error: str


# ==========================================
# NODE 1: PLANNING AGENT
# ==========================================

def planning_node(state: ResearchState):

    print("\n[1/4] Research Planning Agent Running...")

    plan = planning_agent(state["topic"])

    return {
        "objective": plan["objective"],
        "queries": plan["queries"],
        "status": "Planning completed"
    }


# ==========================================
# NODE 2: WEB SEARCH AGENT
# ==========================================

def research_node(state: ResearchState):

    print("\n[2/4] Web Research Agent Running...")

    sources = research_agent(
        queries=state["queries"],
        max_results=state.get("max_results", 5),
        timelimit=state.get("timelimit")
    )

    return {
        "sources": sources,
        "status": "Web research completed"
    }


# ==========================================
# NODE 3: ANALYSIS AGENT
# ==========================================

def analysis_node(state: ResearchState):

    print("\n[3/4] Research Analysis Agent Running...")

    analysis = analysis_agent(
        topic=state["topic"],
        sources=state["sources"]
    )

    return {
        "analysis": analysis,
        "status": "Analysis completed"
    }


# ==========================================
# NODE 4: REPORT GENERATION AGENT
# ==========================================

def report_node(state: ResearchState):

    print("\n[4/4] Report Generation Agent Running...")

    report = report_agent(
        topic=state["topic"],
        analysis=state["analysis"],
        sources=state["sources"]
    )

    return {
        "report": report,
        "status": "Completed"
    }


# ==========================================
# BUILD LANGGRAPH WORKFLOW
# ==========================================

def build_workflow():

    graph = StateGraph(ResearchState)

    graph.add_node(
        "planner",
        planning_node
    )

    graph.add_node(
        "researcher",
        research_node
    )

    graph.add_node(
        "analyst",
        analysis_node
    )

    graph.add_node(
        "report_writer",
        report_node
    )

    graph.add_edge(START, "planner")

    graph.add_edge(
        "planner",
        "researcher"
    )

    graph.add_edge(
        "researcher",
        "analyst"
    )

    graph.add_edge(
        "analyst",
        "report_writer"
    )

    graph.add_edge(
        "report_writer",
        END
    )

    return graph.compile()


research_workflow = build_workflow()


# ==========================================
# EXECUTE RESEARCH WORKFLOW
# ==========================================

def run_research(
    topic,
    max_results=5,
    timelimit=None
):

    if not topic.strip():

        return {
            "status": "Failed",
            "error": "Please enter a research topic."
        }

    try:

        initial_state = {
            "topic": topic,
            "max_results": max_results,
            "timelimit": timelimit,
            "status": "Running"
        }

        result = research_workflow.invoke(
            initial_state
        )

        return result

    except Exception as error:

        return {
            "topic": topic,
            "status": "Failed",
            "error": str(error)
        }


# ==========================================
# WORKFLOW TEST
# ==========================================

if __name__ == "__main__":

    print("\n" + "=" * 60)

    print("AgentResearch AI - Multi-Agent Workflow")

    print("=" * 60)

    topic = """
    Find recent fresher job opportunities in India
    for Agentic AI Engineers, Generative AI Engineers,
    AI Automation Engineers and RAG Developers.
    """

    result = run_research(
        topic=topic,
        max_results=3,
        timelimit="w"
    )

    if result["status"] == "Completed":

        print("\nRESEARCH COMPLETED SUCCESSFULLY")

        print("\nResearch Objective:")
        print(result["objective"])

        print("\nSearch Queries:")

        for query in result["queries"]:
            print("-", query)

        print(
            "\nTotal Sources:",
            len(result["sources"])
        )

        print("\nFINAL RESEARCH REPORT\n")

        print(result["report"])

        with open(
            "research_report.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(result["report"])

        with open(
            "research_results.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                result,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nReports saved successfully.")

    else:

        print("\nResearch Failed")

        print(
            result.get(
                "error",
                "Unknown error"
            )
        )