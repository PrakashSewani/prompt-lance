import os
import json
import discord
import requests
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "http://localhost:5678/webhook/").rstrip("/")
N8N_TEST_WEBHOOK_URL = os.getenv("N8N_TEST_WEBHOOK_URL", "http://localhost:5678/webhook-test/").rstrip("/")


async def _post_to_n8n(webhook_name: str, payload: dict, test: bool = False) -> dict | str:
    base = N8N_TEST_WEBHOOK_URL if test else N8N_WEBHOOK_URL
    try:
        resp = requests.post(
            f"{base}/{webhook_name}",
            json=payload,
            timeout=120,
        )
        if resp.ok:
            try:
                return resp.json()
            except ValueError:
                return resp.text
        return f"n8n returned {resp.status_code}: {resp.text[:500]}"
    except requests.ConnectionError:
        return "Could not connect to n8n. Is it running?"
    except Exception as e:
        return f"Error: {e}"


def _fmt(data) -> str:
    if isinstance(data, dict):
        text = json.dumps(data, indent=2)
    else:
        text = str(data)
    return f"```\n{text[:1900]}\n```"


class Commands(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="lance", description="Run the full prompt refinement pipeline")
    @app_commands.describe(prompt="Your raw idea or request")
    async def lance(self, interaction: discord.Interaction, prompt: str):
        await interaction.response.defer()
        result = await _post_to_n8n("lance", {
            "user": str(interaction.user),
            "channel": str(interaction.channel),
            "prompt": prompt,
            "mode": "full",
        })
        await interaction.followup.send(_fmt(result))

    @app_commands.command(name="quick", description="Fast pipeline — skip clarifying questions and business analysis")
    @app_commands.describe(prompt="Your raw idea or request")
    async def quick(self, interaction: discord.Interaction, prompt: str):
        await interaction.response.defer()
        result = await _post_to_n8n("lance", {
            "user": str(interaction.user),
            "channel": str(interaction.channel),
            "prompt": prompt,
            "mode": "quick",
        })
        await interaction.followup.send(_fmt(result))

    @app_commands.command(name="clarify", description="Intake + SDLC clarifying questions only")
    @app_commands.describe(prompt="Your raw idea or request")
    async def clarify(self, interaction: discord.Interaction, prompt: str):
        await interaction.response.defer()
        result = await _post_to_n8n("lance", {
            "user": str(interaction.user),
            "channel": str(interaction.channel),
            "prompt": prompt,
            "mode": "clarify",
        })
        await interaction.followup.send(_fmt(result))

    @app_commands.command(name="test", description="Test the pipeline with a sample prompt via test webhook")
    @app_commands.describe(prompt="Your test prompt")
    async def test(self, interaction: discord.Interaction, prompt: str):
        await interaction.response.defer()
        result = await _post_to_n8n("", {
            "user": str(interaction.user),
            "channel": str(interaction.channel),
            "prompt": prompt,
            "mode": "full",
        }, test=True)
        await interaction.followup.send(f"**[TEST]** {_fmt(result)}")

    @app_commands.command(name="run", description="Trigger any n8n webhook by name")
    @app_commands.describe(workflow_name="Webhook path to call")
    async def run_workflow(self, interaction: discord.Interaction, workflow_name: str):
        await interaction.response.defer()
        result = await _post_to_n8n(workflow_name, {
            "user": str(interaction.user),
            "channel": str(interaction.channel),
        })
        await interaction.followup.send(_fmt(result))


async def setup(bot: commands.Bot):
    await bot.add_cog(Commands(bot))
