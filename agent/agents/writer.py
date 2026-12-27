from crewai import Agent

from ..prompts import WRITER


def build_writer(llm) -> Agent:
    return Agent(**WRITER, llm=llm)
