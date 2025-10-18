# =======================================================================
# Variáveis de Configuração Padrão
# =======================================================================
# Define o nome do arquivo compose para referência (útil se tiver vários)
COMPOSE_FILE = docker-compose.yaml
# Nome do serviço principal da aplicação Django
APP_SERVICE = web
# Porta de acesso local
PORT = 8000

# =======================================================================
# Comandos Principais
# =======================================================================

.PHONY: build up up-dev down down-v logs status shell migrate createsuperuser clean

# Constrói a imagem Docker (útil para testar o Dockerfile separadamente)
build:
	@echo "--- 🛠️  Construindo imagem do serviço $(APP_SERVICE)..."
	docker compose -f $(COMPOSE_FILE) build $(APP_SERVICE)

# Inicia todos os serviços em modo detached e força a reconstrução da imagem
up: build
	@echo "--- 🚀 Iniciando o ambiente Docker..."
	docker compose -f $(COMPOSE_FILE) up -d

# Inicia todos os serviços SEM reconstruir a imagem (rápido para reinícios)
up-dev:
	@echo "--- 🚀 Iniciando o ambiente Docker (sem rebuild)..."
	docker compose -f $(COMPOSE_FILE) up -d

# Derruba os contêineres e remove redes
down:
	@echo "--- 🛑 Derrubando contêineres e redes..."
	docker compose -f $(COMPOSE_FILE) down

# Derruba contêineres, redes e remove volumes (limpa o banco de dados)
down-v:
	@echo "--- 💣 Derrubando e removendo volumes de dados (DB)..."
	docker compose -f $(COMPOSE_FILE) down -v

# =======================================================================
# Comandos de Acompanhamento e Manutenção
# =======================================================================

# Exibe os logs do serviço principal (Django) em tempo real
logs:
	@echo "--- 📜 Logs do serviço $(APP_SERVICE) (Pressione Ctrl+C para sair)..."
	docker compose -f $(COMPOSE_FILE) logs -f $(APP_SERVICE)

# Exibe o status de todos os contêineres
status:
	@echo "--- 📋 Status dos contêineres:"
	docker compose -f $(COMPOSE_FILE) ps

# Entra no shell do contêiner da aplicação (uv/bash)
shell:
	@echo "--- 💻 Acessando o shell do contêiner $(APP_SERVICE)..."
	docker compose -f $(COMPOSE_FILE) exec $(APP_SERVICE) bash

# Executa as migrações do Django
migrate:
	@echo "--- 🗄️  Executando migrações do Django..."
	docker compose -f $(COMPOSE_FILE) exec $(APP_SERVICE) uv run python manage.py migrate --noinput

# Cria um superusuário no Django
createsuperuser:
	@echo "--- 👤 Criando Superusuário Django..."
	docker compose -f $(COMPOSE_FILE) exec $(APP_SERVICE) uv run python manage.py createsuperuser

# =======================================================================
# Utilitários
# =======================================================================

# Limpa artefatos gerados localmente que não devem ser versionados (ex: caches)
clean:
	@echo "--- ✨ Limpando caches e artefatos locais..."
	# Limpa caches de Python
	find . -type d -name "__pycache__" -exec rm -rf {} +
	# Limpa caches do Ruff e MyPy se existirem
	rm -rf .ruff_cache .mypy_cache
	# Limpa arquivos estáticos e de mídia (opcional se estiverem mapeados para volumes)
	# rm -rf staticfiles media
	@echo "Limpeza concluída."