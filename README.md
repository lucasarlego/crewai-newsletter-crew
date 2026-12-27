# CrewAI newsletter crew

[Português](README.pt-BR.md)

A crew of two agents that writes a short newsletter on any subject. Built with [CrewAI](https://docs.crewai.com/).

**One gathers the facts, the other writes.** The writer is told to use only the facts it received, and each answer ends with
who worked and how many tokens it cost.

## Run it

You need [uv](https://docs.astral.sh/uv/) and a free Gemini key from [Google AI Studio](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/lucasarlego/crewai-newsletter-crew
cd crewai-newsletter-crew
cp .env.example .env          # paste your key in GOOGLE_API_KEY
uv run --env-file .env main.py
```

`exit` quits. The tests use a fake model, so they need no key:

```bash
uv run tests.py
```

## Try it

Each message is a new subject, unrelated to the previous one, and the answer comes in the language you write in:

- "Composting for people who live in apartments"
- "Why do bees matter?"

The newsletter ends with a line like `Researcher > Newsletter writer · 1840 tokens`.

## How it works

```mermaid
flowchart LR
    U[Reader] -->|subject| F[NewsletterDesk]
    F --> G["gather_facts (Researcher)"]
    G -->|five facts, as context| W["write (Newsletter writer)"]
    W -->|newsletter| F
    F -->|text, agents and tokens| U
```

```text
agent/
├── crew.py       start here: puts agents and tasks together
├── agents/       who works: researcher and writer
├── tasks/        what they do: gather the facts and write
├── prompts.py    every text the model reads
├── flow.py       the chat: one run of the crew per message
└── config.py     model, read from the environment
```

## Design decisions

- **The dependency is explicit.** `context=[gather_facts]` says what the writer reads. A third task added later does not
  change it.
- **Tokens come from the model.** Both agents share one `LLM` object, and `result.token_usage` adds its counter once per
  agent, doubling the cost.
- **A Flow holds the chat.** A crew runs once and ends, so the Flow starts a new run for each message.

## Limits

The facts come from the model's own knowledge, with no search: check them before publishing. To ground them, give the
researcher a search tool. Horta Viva, the farming cooperative in the prompts, is fictional.

## License

[MIT](LICENSE)
