"""Texts of the crew. The words in {braces} are filled in by kickoff(inputs={...})."""

RESEARCHER = {
    "role": "Researcher",
    "goal": "Gather objective and useful facts about what the reader asked",
    "backstory": "You separate fact from opinion and discard what you cannot support.",
}

WRITER = {
    "role": "Newsletter writer",
    "goal": "Turn facts into short and clear text",
    "backstory": "You write for busy readers of Horta Viva, a farming cooperative, and never add facts of your own.",
}

GATHER_FACTS = {
    "description": "The reader wrote: {request}\n\nList five relevant facts about this subject, for beginners.",
    "expected_output": "A list of five items, one sentence each, in the language of the reader's message.",
}

# The facts are not mentioned here on purpose: they reach the writer through the task context.
WRITE = {
    "description": "Write this week's newsletter using only the facts you received. The reader wrote: {request}",
    "expected_output": "A text of up to 120 words, with a title, in the language of the reader's message.",
}
