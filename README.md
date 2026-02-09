**Market Research Crew — CrewAI Project**
A two‑agent CrewAI system that performs automated company market research using a web search tool and generates a strategic market research report in Markdown format.
This project was built as part of the Market Research Crew Assignment for the Generative AI & Agentic AI course.

**Project Overview**
This system takes a company domain (e.g., stripe.com) as input and runs a two‑step agent workflow:
1. Researcher Agent
Role: Senior Market Research Analyst
- Uses a web search tool (Serper)
- Collects:
- Company overview
- Products & services
- Target market
- Recent news
- Competitors
2. Analyst Agent
Role: Strategic Business Analyst
- Takes the Researcher’s output
- Produces:
- Executive Summary
- SWOT Analysis
- Strategic Recommendations
- Outputs a final Markdown (.md) report saved in the output/ directory

**Project Structure**
MARKET_RESEARCH_CREW/
│
├── agents/
│   ├── researcher.yaml
│   └── analyst.yaml
│
├── tasks/
│   ├── research_task.yaml
│   └── analysis_task.yaml
│
├── tools/
│   └── search_tool.py
│
├── output/
│   └── <generated_markdown_reports>
│
├── crew.py
├── main.py
├── requirements.txt
└── README.md