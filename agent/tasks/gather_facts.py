from crewai import Agent, Task

from ..prompts import GATHER_FACTS


def build_gather_facts(researcher: Agent) -> Task:
    return Task(**GATHER_FACTS, agent=researcher)
