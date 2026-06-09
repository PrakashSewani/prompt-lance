#!/bin/sh
set -e

# Start n8n in background
n8n start &

# Start Discord bot
cd /app/bot
python3 main.py
