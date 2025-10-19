#!/bin/bash

# Define o modo de falha (se algum comando falhar, o script para)
set -e

# 1. Espera o banco de dados estar disponível
# O docker-compose já faz isso com healthcheck/depends_on, mas este é um bom backup
# Adicione um comando de espera mais sofisticado aqui se necessário (ex: wait-for-it)

# 2. Executa as Migrações (Usando uv run)
echo "--- Executando makemigrations e migrate..."
uv run python manage.py makemigrations
uv run python manage.py migrate --noinput
uv run python manage.py migrate_redis

# 3. Executa a Coleta de Estáticos (Boa prática para produção)
echo "--- Coletando arquivos estáticos..."
uv run python manage.py collectstatic --noinput

# 4. Inicia o Servidor
echo "--- Iniciando servidor Gunicorn com UvicornWorker..."
# Usa o comando passado como argumento para o entrypoint
exec uv run "$@"