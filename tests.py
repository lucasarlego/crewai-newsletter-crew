"""Checks the crew with a fake model: runs in seconds, with no key and no quota."""

import copy
import unittest

from agent import build_agent
from agent.agents import build_researcher, build_writer
from agent.crew import build_crew
from agent.tasks import build_gather_facts, build_write
from crewai import Agent, BaseLLM, Task
from pydantic import PrivateAttr

FACTS = "FACT-1: compost needs air. FACT-2: compost needs water."


class FakeModel(BaseLLM):
    """Follows a script and keeps what it received on each call."""

    model: str = "fake/model"
    _script: list = PrivateAttr(default_factory=list)
    _received: list = PrivateAttr(default_factory=list)

    def call(self, messages, *args, **kwargs):
        self._received.append(copy.deepcopy(messages))
        step = self._script.pop(0) if self._script else "done"
        return step(messages) if callable(step) else step

    async def acall(self, *args, **kwargs):
        return self.call(*args, **kwargs)

    def supports_function_calling(self) -> bool:
        return True  # like Gemini; without it, CrewAI describes the tools in the prompt instead


def fake(*script) -> FakeModel:
    model = FakeModel(model="fake/model")
    model._script = list(script)
    return model


def text(messages, *roles: str) -> str:
    return "\n".join(str(m.get("content")) for m in messages if not roles or m["role"] in roles)


class ChatTest(unittest.TestCase):
    def test_the_researcher_receives_the_request(self):
        model = fake(FACTS)
        answer = str(build_agent(model).handle_turn("compostagem", session_id="test"))
        self.assertIn("compostagem", text(model._received[0]))
        self.assertTrue(answer)


class WriterTest(unittest.TestCase):
    def test_the_writer_is_an_agent_with_its_own_instruction(self):
        model = fake()
        writer = build_writer(model)
        self.assertIsInstance(writer, Agent, "build_writer must return an Agent")
        self.assertIs(writer.llm, model, "the writer must use the model received in llm")
        writer.kickoff("hi")
        prompt = text(model._received[0], "system")
        for part in ("Newsletter writer", "short and clear text", "never add facts of your own"):
            self.assertIn(part, prompt)


class WriteTaskTest(unittest.TestCase):
    def test_the_text_depends_on_the_facts(self):
        model = fake()
        gather, writer = build_gather_facts(build_researcher(model)), build_writer(model)
        write = build_write(writer, gather)
        self.assertIsInstance(write, Task, "build_write must return a Task")
        self.assertIs(write.agent, writer)
        self.assertEqual(write.context, [gather], "use context to point to gather_facts")
        self.assertIn("120 words", write.expected_output)


class CrewTest(unittest.TestCase):
    def test_the_writer_works_on_the_facts_of_the_researcher(self):
        model = fake(FACTS, "NEWSLETTER")
        result = build_crew(model).kickoff(inputs={"request": "compostagem"})
        self.assertEqual(len(model._received), 2, "expected one model call per task")
        self.assertIn("Newsletter writer", text(model._received[1], "system"))
        self.assertIn(FACTS, text(model._received[1]))
        self.assertEqual(result.raw, "NEWSLETTER", "the write task must be the last one")

    def test_the_answer_shows_who_worked_and_the_real_cost(self):
        model = fake(FACTS, "NEWSLETTER")
        model._track_token_usage_internal({"prompt_tokens": 700, "completion_tokens": 77, "total_tokens": 777})
        answer = str(build_agent(model).handle_turn("compostagem", session_id="test"))
        for part in ("NEWSLETTER", "Researcher", "Newsletter writer"):
            self.assertIn(part, answer)
        self.assertNotIn("1554", answer, "counted twice: read the tokens from the model, not from the result")
        self.assertIn("777", answer)


if __name__ == "__main__":
    unittest.main()
