FROM python:3.12-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl wget tini && \
    curl -fsSL https://deb.nodesource.com/setup_20.x | bash - && \
    apt-get install -y --no-install-recommends nodejs && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

RUN npm cache clean --force && npm install -g n8n

WORKDIR /app

COPY src/bot/requirements.txt /app/bot/requirements.txt
RUN pip install --no-cache-dir -r /app/bot/requirements.txt

COPY src/bot/ /app/bot/

COPY init_n8n.py /app/init_n8n.py
COPY ["src/n8n/Prompt Lance.json", "/app/n8n/"]

COPY entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

ENTRYPOINT ["tini", "--", "/app/entrypoint.sh"]
