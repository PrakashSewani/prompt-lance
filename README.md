# Prompt Lance

A Discord bot that transforms messy, vibe-coder prompts into clean, structured prompts for AI coding assistants. Dockerized with n8n for pipeline orchestration.

## How It Works

```
Discord              n8n (in container)       OpenAI GPT
  │                   │                        │
  │ /lance "fix this" │                        │
  │──────────────────>│  AI Agent              │
  │                   │───────────────────────>│
  │                   │<───────────────────────│
  │<── refined prompt─│                        │
```

No human-in-the-loop. One prompt in, one refined prompt out.

---

## Discord Commands

| Command | Description |
|---------|-------------|
| `/lance <prompt>` | Run the full prompt refinement pipeline |
| `/test <prompt>`  | Same as `/lance` but hits the n8n test webhook |
| `/run <workflow>` | Trigger any n8n webhook by name |

---

## Project Structure

```
.
├── src/
│   ├── bot/
│   │   ├── main.py                # Discord bot entry point
│   │   ├── commands.py            # Slash commands — POST to n8n
│   │   ├── prompts/
│   │   │   └── refine.md          # System prompt for the AI stage
│   │   └── requirements.txt
│   └── n8n/
│       └── Prompt Lance.json      # Exported n8n workflow (import into n8n UI)
├── docs/
│   └── pipeline.puml              # PlantUML pipeline diagram
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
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
N8N_WEBHOOK_URL=http://localhost:5678/webhook/
N8N_TEST_WEBHOOK_URL=http://localhost:5678/webhook-test/

# OpenAI (used by n8n AI Agent node)
OPENAI_API_KEY=your_openai_api_key_here
```

---

## Getting Started

### Prerequisites
- Docker
- Discord Bot Token — [Discord Developer Portal](https://discord.com/developers/applications)
- OpenAI API Key

### 1. Configure environment
```bash
cp .env.example .env
# Fill in DISCORD_BOT_TOKEN and OPENAI_API_KEY
```

### 2. Build and run
```bash
docker compose up --build -d
```

### 3. Import the n8n workflow
1. Open `http://localhost:5678`
2. Go to **Workflows** → **Import from File**
3. Select `src/n8n/Prompt Lance.json`
4. Add your OpenAI credentials in the **OpenAI Chat Model** node
5. Add your Discord Bot credentials in the Discord nodes
6. **Activate** the workflow

### 4. Use it
```
/lance something is broken, I keep getting TypeError: cannot read property 'map' of undefined when loading the user list
```

---

## n8n Workflow

The exported workflow (`src/n8n/Prompt Lance.json`) contains:

```
[Webhook /lance] → [Switch: mode]
                      ├─ full  → [AI Agent (refine prompt)] → [Send refined prompt]
                      └─ test  → [Revert Original Message]
```

The AI Agent uses the system prompt from `src/bot/prompts/refine.md` to transform your raw input into a structured prompt.

---

## Running Without Docker (development)

```bash
# Terminal 1: start n8n
docker compose up n8n -d

# Terminal 2: run the bot
cd src/bot
pip install -r requirements.txt
python main.py
```

---

## License

MIT
