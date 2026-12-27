"""The chat. A crew runs once and ends, so this Flow hands each message to a new run."""

from crewai.flow import ConversationConfig, ConversationState, Flow, listen

from .crew import build_crew


@ConversationConfig(trace_scope="turn")
class NewsletterDesk(Flow[ConversationState]):
    llm = None  # the tests put a fake model here

    def route_turn(self, context):
        return "request"

    @listen("request")
    async def write_newsletter(self) -> str:
        """Every message becomes one run of the crew."""
        crew = build_crew(self.llm)
        result = await crew.akickoff(inputs={"request": self.state.current_user_message})
        steps = " > ".join(output.agent for output in result.tasks_output)
        # Both agents share one LLM object, so result.token_usage would count everything twice.
        tokens = crew.agents[0].llm.get_token_usage_summary().total_tokens
        text = f"{result.raw}\n\n---\n{steps} · {tokens} tokens"
        self.append_assistant_message(text)
        return text


def build_agent(llm=None) -> NewsletterDesk:
    desk = NewsletterDesk()
    desk.llm = llm
    return desk
