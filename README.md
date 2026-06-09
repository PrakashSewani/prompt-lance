# Prompt Lance

A Discord bot that captures your ideas and sends them to n8n for structured prompt refinement. The bot is a thin relay — all pipeline logic (AI provider choice, stage orchestration, analysis) lives in n8n.

## How It Works

```
Discord                  n8n                      AI Provider
  │                       │                           │
  │  /lance "build X"     │                           │
  │──────────────────────>│  INTAKE stage             │
  │                       │──────────────────────────>│
  │                       │<──────────────────────────│
  │                       │  CLARIFY stage            │
  │                       │──────────────────────────>│
  │<────── questions ─────│<──────────────────────────│
  │                       │                           │
  │  /answer "answers"    │                           │
  │──────────────────────>│  ARCHITECTURE stage       │
  │                       │──────────────────────────>│
  │                       │  ENGINEERING stage        │
  │                       │──────────────────────────>│
  │                       │  BUSINESS stage           │
  │                       │──────────────────────────>│
  │                       │  SYNTHESIZE stage         │
  │                       │──────────────────────────>│
  │<──── final prompt ────│<──────────────────────────│
```

The bot POSTs your prompt to n8n webhooks with a `mode` parameter (`full`, `quick`, `clarify`). You design the n8n workflow to handle stages, choose your AI provider (OpenAI, Anthropic, local models, etc.), and return the result.

---

## Discord Commands

| Command | Description |
|---------|-------------|
| `/lance <prompt>` | Full pipeline — all 6 stages |
| `/quick <prompt>` | Fast path — architecture + engineering only |
| `/clarify <prompt>` | Intake + SDLC clarifying questions only |
| `/test <prompt>` | Run full pipeline via n8n **test** webhook (for debugging workflows) |
| `/run <workflow>` | Trigger any n8n webhook by name |

### Webhook URLs

| Command | Webhook Base |
|---------|-------------|
| `/lance`, `/quick`, `/clarify`, `/run` | `N8N_WEBHOOK_URL` (production webhook) |
| `/test` | `N8N_TEST_WEBHOOK_URL` (test webhook — uses n8n's "Test URL" from the webhook node) |

Use `/test` while building your n8n workflow. It hits the test webhook URL so you can iterate without activating the workflow.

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
# DISCORD_GUILD_ID=your_guild_id_here   # optional — instant slash command sync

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

### 4. Test it
Type `/test build me a real-time chat app with WebSocket support` in your Discord server. This hits the n8n test webhook so you can debug your workflow in the n8n editor.

### 5. Go live
Switch to `/lance` once your n8n workflow is ready.

---

## What to Build in n8n

Your n8n workflow should:

1. **Webhook node** — listens at `/webhook/lance` (production) and/or `/webhook-test/lance` (test)
2. **Switch node** — routes `full`, `quick`, `clarify` modes
3. **AI nodes** — your choice of provider per stage (OpenAI, Anthropic, local models, etc.)
4. **Respond to Webhook** — sends the final output back to Discord

Each stage receives the original prompt + outputs from previous stages.

### Suggested n8n workflow structure

```
[Webhook] → [Switch: mode]
              ├─ full    → INTAKE → CLARIFY → [Wait for /answer] → ARCH → ENGINEER → BUSINESS → SYNTH → [Respond]
              ├─ quick   → INTAKE → ARCH → ENGINEER → SYNTH → [Respond]
              └─ clarify → INTAKE → CLARIFY → [Respond]
```

---

## Pipeline Stages

| Stage | Purpose | Output |
|-------|---------|--------|
| **INTAKE** | Parse raw input, extract intent, estimate scope | intent, keywords, scope |
| **CLARIFY** | SDLC-style questions to reduce ambiguity | questions[] |
| **ARCHITECTURE** | System design, component mapping, patterns | components, patterns, data flow |
| **ENGINEERING** | Function internals, signatures, edge cases | functions[], edge cases |
| **BUSINESS** | Feasibility, confidence index, risk assessment | feasibility, confidence, risks |
| **SYNTHESIZE** | Combine all into one optimized prompt | final prompt |

---

## PlantUML Diagram

See [`docs/pipeline.puml`](docs/pipeline.puml) for the full pipeline flow diagram. Render with [PlantUML](https://www.plantuml.com/plantuml/).

---

## License

MIT
