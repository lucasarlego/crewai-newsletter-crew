from crewai import Agent

from ..prompts import RESEARCHER


def build_researcher(llm) -> Agent:
    # ** turns the dictionary into role=..., goal=... and backstory=...
    return Agent(**RESEARCHER, llm=llm)
