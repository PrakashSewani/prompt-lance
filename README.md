# Prompt Lance

A Discord bot that transforms messy, vibe-coder prompts into clean, structured prompts for AI coding assistants. Everything runs in one Docker container: the Discord bot (Python) and the n8n workflow engine (Node.js) with an AI Agent pipeline.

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
│       └── Prompt Lance.json      # Exported n8n workflow (auto-imported on first run)
├── docs/
│   ├── pipeline.puml              # PlantUML pipeline diagram
│   ├── TERMS_OF_SERVICE.md        # Bot Terms of Service (required for Discord verification)
│   └── PRIVACY_POLICY.md          # Bot Privacy Policy (required for Discord verification)
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── init_n8n.py                  # Auto-imports credentials + workflow on first start
├── .env
├── .env.example
├── .gitignore
└── README.md
```

---

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) installed
- A Discord Bot Token
- An AI model API key (OpenAI recommended, but you can swap the model)

---

## Getting Started

### 1. Configure your environment

Copy the example file and fill in your real credentials:

```bash
cp .env.example .env
```

Edit `.env` and set at least:

```bash
# Required: Discord Bot Token
DISCORD_BOT_TOKEN=your_discord_bot_token_here

# Required: OpenAI API Key (or another provider — see Swapping the AI Model below)
OPENAI_API_KEY=sk-your-openai-api-key-here

# Optional: Discord Guild ID for instant slash command sync
# DISCORD_GUILD_ID=your_guild_id_here
```

> **Heads up:** The `OPENAI_API_KEY` is used to auto-create your OpenAI credential inside n8n on first run. If you leave it blank, the workflow will still import, but the AI node will be missing credentials.

---

### 2. Build and run

```bash
docker compose up --build -d
```

This builds a single container named `prompt-lance` that runs:
- **n8n** on `http://localhost:5678`
- **Discord bot** in the same container

---

### 3. Check the logs

```bash
docker compose logs -f
```

On first run you will see:
```
[init] Importing credentials...
[init] Credentials imported successfully.
[init] Importing workflow...
[init] Workflow imported successfully.
[init] Initialization complete.
```

After that, n8n and the Discord bot start automatically.

---

### 4. Open n8n and activate the workflow

1. Go to `http://localhost:5678`
2. Log in (n8n prompts you to create an owner account on first visit)
3. You should already see the **Prompt Lance** workflow listed
4. Click it, then click **Activate** (toggle in the top-right)

> **Note:** The workflow imports with **active = false** for safety. You must activate it manually.

---

### 5. Use the bot in Discord

Invite your bot to a server and type:

```
/lance something is broken, I keep getting TypeError: cannot read property 'map' of undefined when loading the user list
```

The bot sends your raw prompt to n8n, the AI Agent refines it, and the polished prompt is posted back to the channel.

---

## Setting Up a Discord Bot (Step-by-Step)

If you don't have a Discord bot yet, here's the full walkthrough:

### 1. Create a Discord Application

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click **New Application** (top-right)
3. Give it a name (e.g. `Prompt Lance`) and click **Create**

### 2. Enable Bot User

1. In the left sidebar, click **Bot**
2. Click **Add Bot** → **Yes, do it!**
3. Under **Token**, click **Reset Token** and copy the new token
4. Paste that token into your `.env` as `DISCORD_BOT_TOKEN`

> **Keep this token secret.** Anyone with it can control your bot.

### 3. Enable Privileged Intents

While still on the **Bot** page, scroll down to **Privileged Gateway Intents** and enable:
- **Message Content Intent** (required for the bot to read slash command inputs)

Click **Save Changes**.

### 4. Invite the Bot to Your Server

1. In the left sidebar, click **OAuth2** → **URL Generator**
2. Under **Scopes**, check **bot**
3. Under **Bot Permissions**, check at least:
   - **Send Messages**
   - **Read Message History**
   - **Use Slash Commands**
4. Copy the generated URL at the bottom, paste it in your browser, and select your server

### 5. Optional: Instant Slash Command Sync

Normally, Discord takes up to 1 hour to sync slash commands globally. If you want them to appear instantly:

1. Right-click your server name → **Copy Server ID** (requires Developer Mode enabled in Discord settings)
2. Paste that ID into your `.env` as `DISCORD_GUILD_ID`

---

## What If You Don't Have an OpenAI API Key?

No problem. You have a few options:

### Option A: Get a Free / Cheap OpenAI Key

1. Go to [platform.openai.com](https://platform.openai.com)
2. Sign up and go to **API Keys** → **Create new secret key**
3. Copy the key into your `.env` as `OPENAI_API_KEY`

You get free credits when you sign up for the first time.

### Option B: Use a Different AI Provider

The workflow uses an **OpenAI Chat Model** node by default, but you can swap it for any other model n8n supports.

**Supported alternatives:**
- **Anthropic Claude** — uses `anthropicApi` credentials
- **Google Gemini** — uses `googlePalmApi` credentials
- **Local / Self-hosted** — Ollama, LM Studio, or any OpenAI-compatible API

**How to swap the model in n8n:**

1. Open `http://localhost:5678`
2. Open the **Prompt Lance** workflow
3. Find the **OpenAI Chat Model** node (connected to the **AI Agent** node)
4. Click it and select a different **Model** from the dropdown
   - For Claude: choose **Claude** and set your Anthropic API key
   - For Gemini: choose **Google Gemini**
   - For Ollama / Local: choose **OpenAI-compatible API** and set the base URL to your local server
5. Click **Save**
6. **Activate** the workflow

> **Important:** If you change the model provider, the auto-imported credential won't match. You need to either:
> - Add a new credential in the n8n UI for the new provider, or
> - Keep the `OPENAI_API_KEY` in `.env` but use an OpenAI-compatible proxy (like OpenRouter or LiteLLM)

---

## Swapping the AI Model in the Workflow

If you don't have OpenAI but have another provider, here's exactly what to do:

### Using Claude (Anthropic)

1. In the n8n workflow, click the **OpenAI Chat Model** node
2. In the top-left of the node panel, click the node name and change it to **Anthropic Chat Model**
3. **Credentials** → **Create New Credential**
4. Choose **Anthropic API** and paste your API key
5. Click **Save**, then **Test step** to verify it works

### Using Google Gemini

1. Click the **OpenAI Chat Model** node
2. Change the node to **Google Gemini Chat Model**
3. **Credentials** → **Create New Credential**
4. Choose **Google PaLM API** and paste your API key

### Using a Local Model (Ollama / LM Studio)

1. Click the **OpenAI Chat Model** node
2. Keep the node type as **OpenAI Chat Model** (n8n uses OpenAI-compatible format)
3. In the node settings, find **Options** → **Base URL**
4. Set it to your local endpoint:
   - Ollama: `http://host.docker.internal:11434/v1`
   - LM Studio: `http://host.docker.internal:1234/v1`
5. **Credentials** → **Create New Credential**
6. Choose **OpenAI API** and set the API key to `ollama` (or whatever your local server expects)
7. In the **Model** field, type the exact model name your local server serves (e.g. `llama3.2`, `codellama`, `qwen2.5-coder`)

> **Note:** For local models, you may need to adjust the system prompt in `src/bot/prompts/refine.md` since smaller models sometimes need simpler instructions.

---

## Environment Variables Reference

```bash
# Discord Bot (required)
DISCORD_BOT_TOKEN=your_discord_bot_token_here

# Optional: sync slash commands instantly to one server
DISCORD_GUILD_ID=your_guild_id_here

# OpenAI (auto-imported into n8n on first run)
OPENAI_API_KEY=your_openai_api_key_here

# n8n Webhooks (used by the Discord bot to trigger workflows)
N8N_WEBHOOK_URL=http://localhost:5678/webhook/
N8N_TEST_WEBHOOK_URL=http://localhost:5678/webhook-test/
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
# Terminal 1: start n8n locally
npx n8n

# Terminal 2: run the bot
cd src/bot
pip install -r requirements.txt
python main.py
```

> **Note:** You will need to manually import the workflow and set credentials in the n8n UI when running without Docker.

---

## Troubleshooting

### The bot doesn't respond to `/lance`

1. Check `docker compose logs` for errors
2. Make sure the **Prompt Lance** workflow is **Activated** in n8n
3. Verify your `DISCORD_BOT_TOKEN` is correct and the bot is invited to the server

### The AI Agent returns errors

1. Check if the **OpenAI Chat Model** node has a valid credential
2. If you changed the model, verify the new credential is created and selected
3. Check `docker compose logs` for n8n error messages

### The workflow didn't import automatically

1. Check `docker compose logs` for the `[init]` lines
2. If you see an error, try removing the volume and restarting:
   ```bash
   docker compose down -v
   docker compose up --build -d
   ```

---

## Legal & Compliance

If you are submitting this bot for Discord verification or running it in a public server, you must provide:

- **Terms of Service:** [`docs/TERMS_OF_SERVICE.md`](docs/TERMS_OF_SERVICE.md)
- **Privacy Policy:** [`docs/PRIVACY_POLICY.md`](docs/PRIVACY_POLICY.md)

These documents cover:
- What data the bot collects (Discord User IDs, message content, server/channel IDs)
- How data is processed (sent to n8n and the configured AI provider)
- Data retention practices
- User rights and contact information
- Prohibited use and liability limitations

You should update the contact information in both documents before publishing your bot.

---

## License

MIT
