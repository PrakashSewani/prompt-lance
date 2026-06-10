import json
import os
import subprocess
import sys

N8N_DATA_DIR = os.path.expanduser("/home/node/.n8n")
INIT_FLAG = os.path.join(N8N_DATA_DIR, ".initialized")
CREDENTIALS_FILE = "/tmp/n8n_credentials.json"
WORKFLOW_FILE = "/app/n8n/Prompt Lance.json"

def main():
    if os.path.exists(INIT_FLAG):
        print("[init] n8n already initialized, skipping.")
        return

    os.makedirs(N8N_DATA_DIR, exist_ok=True)

    openai_key = os.getenv("OPENAI_API_KEY", "").strip()
    discord_token = os.getenv("DISCORD_BOT_TOKEN", "").strip()

    if not openai_key:
        print("[init] WARNING: OPENAI_API_KEY is not set. The OpenAI credential will be empty.")
    if not discord_token:
        print("[init] WARNING: DISCORD_BOT_TOKEN is not set. The Discord credential will be empty.")

    credentials = []
    if openai_key:
        credentials.append({
            "id": "pO1Lc4VPUjHs242m",
            "name": "OpenAI account",
            "type": "openAiApi",
            "data": {"apiKey": openai_key}
        })
    if discord_token:
        credentials.append({
            "id": "pruyI3XUVLE0Infc",
            "name": "Discord Bot account",
            "type": "discordBotApi",
            "data": {"auth": discord_token}
        })

    if credentials:
        with open(CREDENTIALS_FILE, "w") as f:
            json.dump(credentials, f)
        print("[init] Importing credentials...")
        result = subprocess.run(
            ["n8n", "import:credentials", "--input", CREDENTIALS_FILE],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            print("[init] Credential import stderr:", result.stderr, file=sys.stderr)
        else:
            print("[init] Credentials imported successfully.")
    else:
        print("[init] No credentials to import.")

    if os.path.exists(WORKFLOW_FILE):
        print("[init] Importing workflow...")
        result = subprocess.run(
            ["n8n", "import:workflow", "--input", WORKFLOW_FILE],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            print("[init] Workflow import stderr:", result.stderr, file=sys.stderr)
        else:
            print("[init] Workflow imported successfully.")
    else:
        print(f"[init] Workflow file not found: {WORKFLOW_FILE}")

    with open(INIT_FLAG, "w") as f:
        f.write("initialized")
    print("[init] Initialization complete.")

if __name__ == "__main__":
    main()
