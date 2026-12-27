# Boletim com uma crew do CrewAI

[English](README.md)

Uma crew de dois agentes que escreve um boletim curto sobre qualquer tema. Feita com o [CrewAI](https://docs.crewai.com/).

**Um levanta os fatos, o outro escreve.** O redator é instruído a usar só os fatos que recebeu, e cada resposta termina com
quem trabalhou e quantos tokens custou.

## Como rodar

Você precisa do [uv](https://docs.astral.sh/uv/) e de uma chave gratuita do Gemini, do
[Google AI Studio](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/lucasarlego/crewai-newsletter-crew
cd crewai-newsletter-crew
cp .env.example .env          # cole a sua chave em GOOGLE_API_KEY
uv run --env-file .env main.py
```

`exit` encerra. Os testes usam um modelo falso e não precisam de chave:

```bash
uv run tests.py
```

## Experimente

Cada mensagem é um tema novo, sem relação com a anterior, e a resposta vem no idioma em que você escrever:

- "Compostagem para quem mora em apartamento"
- "Por que as abelhas são importantes?"

O boletim termina com uma linha como `Researcher > Newsletter writer · 1840 tokens`.

## Como funciona

```mermaid
flowchart LR
    U[Leitor] -->|tema| F[NewsletterDesk]
    F --> G["gather_facts (Researcher)"]
    G -->|cinco fatos, por context| W["write (Newsletter writer)"]
    W -->|boletim| F
    F -->|texto, agentes e tokens| U
```

```text
agent/
├── crew.py       comece aqui: junta agentes e tarefas
├── agents/       quem trabalha: pesquisador e redator
├── tasks/        o que fazem: levantar os fatos e escrever
├── prompts.py    todos os textos que o modelo lê
├── flow.py       o chat: uma execução da crew por mensagem
└── config.py     modelo, lido do ambiente
```

## Decisões de projeto

- **A dependência é explícita.** `context=[gather_facts]` diz o que o redator lê. Uma terceira tarefa, criada depois, não
  muda isso.
- **Os tokens vêm do modelo.** Os dois agentes usam o mesmo objeto `LLM`, e `result.token_usage` soma o contador dele uma
  vez por agente, o que dobra o custo.
- **Um Flow cuida do chat.** Uma crew executa e termina, então o Flow inicia uma execução nova a cada mensagem.

## Limites

Os fatos vêm do conhecimento do modelo, sem busca: confira antes de publicar. Para embasá-los, dê uma ferramenta de busca ao
pesquisador. A cooperativa Horta Viva, citada nos prompts, é fictícia.

## Licença

[MIT](LICENSE)
