# Docker Lessons 🐳

Um projeto Django com Docker Compose para aprendizado e demonstração de containerização de aplicações web.

## 📋 Visão Geral

Este projeto implementa uma aplicação Django simples com PostgreSQL, demonstrando boas práticas de containerização usando Docker e Docker Compose. A aplicação inclui uma API REST construída com Django Ninja e está configurada para desenvolvimento e produção.

## 🏗️ Arquitetura

- **Backend**: Django 5.2+ com Django Ninja para API REST
- **Banco de Dados**: PostgreSQL 16 (Alpine)
- **Gerenciador de Pacotes**: UV (rápido e eficiente)
- **Servidor ASGI**: Uvicorn com Gunicorn
- **Containerização**: Docker com multi-stage builds

## 🚀 Início Rápido

### Pré-requisitos

- Docker e Docker Compose instalados
- Make (opcional, para comandos simplificados)

### Executando o Projeto

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd docker_lessons

# Inicie o ambiente completo
make up

# Ou usando Docker Compose diretamente
docker compose up -d
```

A aplicação estará disponível em: http://localhost:8888

### Comandos Úteis

```bash
# Ver logs da aplicação
make logs

# Acessar shell do container
make shell

# Executar migrações
make migrate

# Criar superusuário
make createsuperuser

# Parar serviços
make down

# Parar e remover volumes (limpa banco)
make down-v
```

## 🔧 Configuração

### Variáveis de Ambiente

O projeto utiliza variáveis de ambiente para configuração:

```bash
# Django
SECRET_KEY=secret_key_django_docker_test
DEBUG=True
ALLOWED_HOSTS=*

# Banco de Dados
DB_ENGINE=django.db.backends.postgresql
DB_NAME=postgres_docker_test
DB_USER=postgres_docker_test
DB_PASSWORD=postgres_docker_test
DB_HOST=db
DB_PORT=5432
```

### Estrutura do Projeto

```
docker_lessons/
├── core/                    # Configurações Django
│   ├── settings.py         # Configurações da aplicação
│   ├── urls.py             # Rotas principais
│   └── wsgi.py             # WSGI application
├── docker-compose.yaml     # Orquestração dos serviços
├── Dockerfile              # Imagem da aplicação
├── Makefile                # Comandos simplificados
├── pyproject.toml          # Dependências Python
└── manage.py               # CLI Django
```

## 🛠️ Desenvolvimento

### Dependências

O projeto utiliza UV para gerenciamento de dependências:

- **Produção**: Django, Django Ninja, psycopg2-binary, uvicorn
- **Desenvolvimento**: Ruff (linting)

### Dockerfile Multi-Stage

O Dockerfile implementa uma estratégia multi-stage:

1. **Builder**: Instala dependências e ferramentas de build
2. **Final**: Imagem otimizada apenas com runtime necessário

### Volumes

- **Desenvolvimento**: Código mapeado para hot-reload
- **Dados**: Volume persistente para PostgreSQL

## 📡 API

A aplicação expõe uma API REST com Django Ninja:

- **Endpoint**: `/api/`
- **Documentação**: Disponível em `/api/docs`
- **Teste**: `GET /api/hello` retorna mensagem de saudação

### 🔍 Redis-OM Integration

O projeto implementa **Redis-OM** para operações eficientes de busca e cache:

- **Modelo**: `User` com campos indexáveis (email, cpf)
- **Endpoints**: CRUD completo em `/api/users/`
- **Busca**: RedisSearch para consultas rápidas por email
- **Comandos**: 
  - `python manage.py migrate_redis` - Cria índices
  - `python manage.py test_redis_om` - Testa funcionalidade

## 🗄️ Banco de Dados

### PostgreSQL

- **Versão**: 16 (Alpine)
- **Health Check**: Configurado para aguardar inicialização
- **Persistência**: Volume nomeado `postgres_data`

### Migrações

```bash
# Executar migrações
make migrate

# Ou diretamente
docker compose exec web uv run python manage.py migrate
```

## 🔍 Monitoramento

### Logs

```bash
# Logs em tempo real
make logs

# Logs de todos os serviços
docker compose logs -f
```

### Status dos Containers

```bash
make status
```

## 🧹 Manutenção

### Limpeza

```bash
# Limpar caches locais
make clean

# Remover volumes (cuidado: apaga dados)
make down-v
```

### Rebuild

```bash
# Reconstruir imagem
make build

# Reiniciar sem rebuild
make up-dev
```

## 🎯 Objetivos de Aprendizado

Este projeto demonstra:

- ✅ Containerização de aplicações Django
- ✅ Orquestração com Docker Compose
- ✅ Multi-stage builds para otimização
- ✅ Configuração de banco PostgreSQL
- ✅ Health checks e dependências
- ✅ Volumes para persistência e desenvolvimento
- ✅ Gerenciamento de dependências com UV
- ✅ API REST com Django Ninja

## 📚 Recursos Adicionais

- [Docker Documentation](https://docs.docker.com/)
- [Django Documentation](https://docs.djangoproject.com/)
- [Django Ninja](https://django-ninja.rest-framework.com/)
- [UV Package Manager](https://github.com/astral-sh/uv)

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é para fins educacionais e de demonstração.
