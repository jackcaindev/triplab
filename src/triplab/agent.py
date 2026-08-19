from crewai import LLM, Agent, Crew, Task
from crewai_tools import TavilySearchTool

from triplab import config
from triplab.schema import Recommendations


def build_crew() -> Crew:
    researcher = Agent(
        role="Travel researcher",
        goal="Answer the question using search, not prior knowledge",
        backstory="You research a specific trip to Amsterdam and the Mosel valley, October 2026.",
        tools=[TavilySearchTool(max_results=config.SEARCH_RESULTS)],
        llm=LLM(model=config.MODEL),
        max_iter=config.MAX_ITER,
        verbose=True,
    )
    task = Task(
        description="{question}\n\nBase: {base}. Timeframe: October 2026.",
        expected_output="3-5 cards, each ranked against the others.",
        agent=researcher,
        output_pydantic=Recommendations,
    )
    return Crew(agents=[researcher], tasks=[task], max_rpm=config.MAX_RPM, verbose=True)


def run_research(question: str, base: str = "Koblenz"):
    result = build_crew().kickoff(inputs={"question": question, "base": base})
    return result.pydantic, result