# Prompt Lance

A Discord bot that transforms messy, vibe-coder prompts into clean, structured prompts for AI coding assistants. Paste your rough idea, error, or complaint — get back a production-ready prompt.

## How It Works

```
Discord              n8n                    Ollama (local)
  │                   │                        │
  │ /lance "fix this" │                        │
  │──────────────────>│  INTAKE                │
  │                   │───────────────────────>│
  │                   │<───────────────────────│
  │                   │  CLARIFY (auto-fill)   │
  │                   │───────────────────────>│
  │                   │<───────────────────────│
  │                   │  ARCHITECTURE          │
  │                   │───────────────────────>│
  │                   │<───────────────────────│
  │                   │  ENGINEERING           │
  │                   │───────────────────────>│
  │                   │<───────────────────────│
  │                   │  SYNTHESIZE            │
  │                   │───────────────────────>│
  │                   │<───────────────────────│
  │<── final prompt ──│                        │
```

No human-in-the-loop. No questions back. The model runs all 5 stages and decides how much depth each one needs based on your input.

---

## Discord Commands

| Command | Description |
|---------|-------------|
| `/lance <prompt>` | Run the full prompt refinement pipeline |
| `/test <prompt>` | Same as `/lance` but hits the n8n test webhook |
| `/run <workflow>` | Trigger any n8n webhook by name |

That's it. One command. Full pipeline. Every time.

---

## Request Payload

Every `/lance` and `/test` sends this to n8n:

```json
{
  "user": "username",
  "user_id": 123456789,
  "channel": "channel-name",
  "prompt": "your raw input",
  "mode": "full"
}
```

---

## Project Structure

```
.
├── bot/
│   ├── main.py                # Discord bot entry point
│   ├── commands.py            # Slash commands — POST to n8n
│   └── requirements.txt
├── docs/
│   └── pipeline.puml          # PlantUML pipeline diagram
├── n8n/
│   └── docker-compose.yml     # n8n instance
├── .env
├── .env.example
├── .gitignore
└── README.md
```

---

## Environment Variables

```bash
# Discord Bot
DISCORD_BOT_TOKEN=your_discord_bot_token_here
DISCORD_GUILD_ID=your_guild_id_here

# n8n Webhooks
N8N_WEBHOOK_URL=http://localhost:5678/webhook/          # production
N8N_TEST_WEBHOOK_URL=http://localhost:5678/webhook-test/ # test (used by /test)
```

---

## Getting Started

### Prerequisites
- Python 3.11+
- Discord Bot Token — [Discord Developer Portal](https://discord.com/developers/applications)
- Docker (for n8n)
- Ollama running locally

### 1. Configure environment
```bash
cp .env.example .env
# Fill in DISCORD_BOT_TOKEN
```

### 2. Start n8n
```bash
cd n8n && docker compose up -d
```
Open `http://localhost:5678` and build your pipeline workflow.

### 3. Run the bot
```bash
cd bot && pip install -r requirements.txt && python main.py
```

### 4. Use it
```
/lance something is broken, I keep getting TypeError: cannot read property 'map' of undefined when loading the user list
```

---

## n8n Workflow Design

Single linear flow — no switch nodes needed:

```
[Webhook /lance]
    → INTAKE (parse intent, extract error/scope)
    → CLARIFY (model fills gaps, lists assumptions)
    → ARCHITECTURE (system-level context)
    → ENGINEERING (function-level detail)
    → SYNTHESIZE (combine into final prompt)
    → [Respond to Webhook]
```

Each stage receives the original prompt + outputs from all previous stages.

---

## Pipeline Stages

| Stage | What It Does |
|-------|--------------|
| **INTAKE** | Parse what you're actually trying to do. Extract intent, error messages, scope. |
| **CLARIFY** | Model fills in missing context on its own. Lists assumptions, not questions. |
| **ARCHITECTURE** | System-level thinking — what components are involved, what patterns apply. |
| **ENGINEERING** | Function-level detail — signatures, logic, edge cases, error handling. |
| **SYNTHESIZE** | Combines everything into one clean, structured prompt for Copilot/Kilo/Cursor. |

---

## PlantUML Diagram

See [`docs/pipeline.puml`](docs/pipeline.puml).

---

## License

MIT
