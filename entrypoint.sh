#!/bin/sh
set -e

# Initialize n8n (credentials + workflow) on first run
python3 /app/init_n8n.py

# Start n8n in background
n8n start &

# Start Discord bot
cd /app/bot
python3 main.py
