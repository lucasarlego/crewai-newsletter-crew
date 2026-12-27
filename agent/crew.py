"""Puts agents and tasks together."""

from crewai import LLM, Crew, Process

from .agents import build_researcher, build_writer
from .config import MODEL
from .tasks import build_gather_facts, build_write


def build_crew(llm=None) -> Crew:
    llm = llm or LLM(model=MODEL)
    researcher, writer = build_researcher(llm), build_writer(llm)
    gather_facts = build_gather_facts(researcher)
    write = build_write(writer, gather_facts)
    return Crew(
        agents=[researcher, writer],
        tasks=[gather_facts, write],
        process=Process.sequential,
    )
