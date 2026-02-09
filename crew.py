import yaml
from pathlib import Path

import os
os.environ["CREWAI_DISABLE_TOKEN_COUNTING"] = "true"
from crewai import Agent, Task, Crew, Process
from tools.search_tool import get_search_tool

from crewai.llm import LLM

BASE_DIR = Path(__file__).parent

def load_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def build_crew(company_domain: str) -> Crew:
    # Load YAML files
    researcher_cfg = load_yaml(BASE_DIR / "agents" / "researcher.yaml")
    analyst_cfg = load_yaml(BASE_DIR / "agents" / "analyst.yaml")
    research_task_cfg = load_yaml(BASE_DIR / "tasks" / "research_task.yaml")
    analysis_task_cfg = load_yaml(BASE_DIR / "tasks" / "analysis_task.yaml")

    # Tools
    search_tool = get_search_tool()

    # Agents
    researcher = Agent(
        name=researcher_cfg["name"],
        role=researcher_cfg["role"],
        goal=researcher_cfg["goal"],
        backstory=researcher_cfg["backstory"],
        tools=[search_tool],
        llm="groq/llama-3.1-8b-instant",
        verbose=True,
    )

    analyst = Agent(
        name=analyst_cfg["name"],
        role=analyst_cfg["role"],
        goal=analyst_cfg["goal"],
        backstory=analyst_cfg["backstory"],
        llm="groq/llama-3.1-8b-instant",
        verbose=True,
    )

    # Tasks
    research_task = Task(
        description=research_task_cfg["description"] + f"\nCompany domain: {company_domain}",
        expected_output=research_task_cfg["expected_output"],
        agent=researcher,
    )

    analysis_task = Task(
        description=analysis_task_cfg["description"],
        expected_output=analysis_task_cfg["expected_output"],
        agent=analyst,
        context=[research_task],  # Analyst uses Researcher output
    )

    # Build Crew
    crew = Crew(
        agents=[researcher, analyst],
        tasks=[research_task, analysis_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew