from crewai import Agent, Task

from ..prompts import WRITE


def build_write(writer: Agent, gather_facts: Task) -> Task:
    return Task(
        **WRITE,
        agent=writer,
        context=[gather_facts],
    )
