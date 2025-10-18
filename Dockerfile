# --- FASE 1: BUILDER (Instala dependências e uv) ---
FROM python:3.12-slim AS builder

# Instala uv (rápido e limpo) e as ferramentas de build (libpq-dev para psycopg2)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copia os arquivos de configuração de dependência
COPY pyproject.toml uv.lock ./

# Instala as dependências de produção.
# Usamos `uv sync` para instalar diretamente no sistema Python (mais limpo no contêiner)
RUN uv sync --locked --no-dev

# --- FASE 2: FINAL (Imagem de produção leve) ---
FROM python:3.12-slim AS final

# Instala apenas as bibliotecas de sistema necessárias para rodar (ex: libs do psycopg2)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    && rm -rf /var/lib/apt/lists/*

# Configurações de Ambiente (uso de variáveis do .env)
ENV PYTHONUNBUFFERED=1

# 1. Copia o ambiente de dependências instaladas e binários da FASE 1
ENV PYTHON_VERSION=3.12
COPY --from=builder /usr/local/lib/python${PYTHON_VERSION}/site-packages /usr/local/lib/python${PYTHON_VERSION}/site-packages
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# 2. Copia o código da aplicação
# Como o manage.py e o diretório 'core' estão na raiz, copiamos tudo
COPY . /app

# Torna o script entrypoint executável
RUN chmod +x /app/entrypoint.sh

# 3. Comando de Execução (O ENTRYPOINT executa o script)
ENTRYPOINT ["/app/entrypoint.sh"]
# O CMD agora é apenas o que o entrypoint.sh deve EXECUTAR após as tarefas de pré-execução
CMD ["gunicorn", "core.asgi:application", "-k", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000", "--workers", "4"]