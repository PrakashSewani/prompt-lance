# Prompt Lance — Privacy Policy

Last updated: June 10, 2026

## 1. Introduction

This Privacy Policy explains how Prompt Lance ("the Bot", "we", "us") collects, uses, stores, and protects your data when you use the Discord bot.

## 2. Data We Collect

### 2.1 Discord Data
When you interact with the Bot, we may receive:
- **Your Discord User ID** — to identify who sent a command
- **Your Discord Username** — for logging and debugging
- **Message Content** — the text you submit via `/lance`, `/test`, or `/run` commands
- **Server (Guild) ID** — to route webhook responses to the correct channel
- **Channel ID** — to send refined prompts back to the correct channel

### 2.2 AI Processing Data
Your message content is sent to the configured AI model provider (e.g., OpenAI) for prompt refinement. This is necessary for the Bot to function.

## 3. How We Use Your Data

We use your data solely to:
- Process and respond to your commands
- Send refined prompts back to the Discord channel
- Log errors and debug issues (without storing message content long-term)
- Improve the Bot's reliability

We do **not**:
- Sell your data to third parties
- Use your data for advertising or profiling
- Retain message content longer than necessary for processing

## 4. Data Storage and Retention

### 4.1 Local Storage
- The Bot runs inside a Docker container on your own infrastructure (or the infrastructure of the person running it)
- Data is processed locally within the container unless sent to external AI APIs
- The Bot does not persistently store your messages in a database

### 4.2 n8n Workflow Data
- n8n may temporarily store execution data in its SQLite database (located in the container volume)
- Execution data is subject to n8n's data retention policies and can be cleared by the server administrator

### 4.3 AI Provider Data
- When you use `/lance` or `/test`, your message content is sent to the configured AI provider
- These providers have their own privacy policies and data retention practices
- We recommend reviewing OpenAI's Privacy Policy (or your chosen provider's policy)

### 4.4 Retention Period
- Discord message content is processed in real-time and not retained after the response is sent
- Execution logs may be retained for up to 30 days for debugging purposes
- You can request deletion of any stored data by contacting the server administrator

## 5. Data Sharing

We do not share your data with third parties except:
- **Discord** — required for the Bot to function (sending/receiving messages)
- **n8n** — the workflow engine inside the container processes your command
- **AI Model Provider** — your prompt is sent to the configured AI API for refinement

## 6. Your Rights

Depending on your jurisdiction, you may have the right to:
- **Access** — request what data we hold about you
- **Deletion** — request deletion of your data
- **Restriction** — ask us to stop processing your data
- **Objection** — object to how we use your data

To exercise these rights, contact the server administrator running the Bot.

## 7. Data Security

We take reasonable measures to protect your data:
- The Bot runs in a containerized environment with restricted access
- API keys (Discord, OpenAI) are stored in environment variables, not in code
- No persistent storage of user messages in external databases

However, no system is completely secure. We cannot guarantee absolute security of data transmitted over the internet.

## 8. Children's Privacy

The Bot is not intended for children under the minimum age required by Discord (13 years old, or 16 in the EU). We do not knowingly collect data from children.

## 9. Changes to This Policy

We may update this Privacy Policy from time to time. Changes will be posted with an updated "Last updated" date. Continued use of the Bot after changes constitutes acceptance.

## 10. Contact

For privacy-related questions or data deletion requests, contact the server administrator or project maintainer through the Discord server or the project's repository.

## 11. Third-Party Privacy Policies

- [Discord Privacy Policy](https://discord.com/privacy)
- [OpenAI Privacy Policy](https://openai.com/privacy) (if using OpenAI)
- [n8n Privacy Policy](https://n8n.io/legal/#privacy)
