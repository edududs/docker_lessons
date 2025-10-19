from django.core.management.base import BaseCommand

from app.redis_model import User


class Command(BaseCommand):
    help = "Testa a conexão e funcionalidade do redis-om"

    def handle(self, *args, **options):
        try:
            # Teste 1: Criar um usuário
            self.stdout.write("🧪 Testando criação de usuário...")
            test_user = User(
                user_id="test_001",
                email="teste@exemplo.com",
                password="senha123",
                cpf="12345678901",
            )
            test_user.save()
            self.stdout.write(self.style.SUCCESS("✅ Usuário criado com sucesso!"))

            # Teste 2: Buscar o usuário
            self.stdout.write("🔍 Testando busca por ID...")
            found_user = User.get("test_001")
            self.stdout.write(f"✅ Usuário encontrado: {found_user.email}")

            # Teste 3: Buscar por email usando RedisSearch
            self.stdout.write("🔍 Testando busca por email...")
            users_by_email = User.find(User.email == "teste@exemplo.com").all()
            self.stdout.write(f"✅ Encontrados {len(users_by_email)} usuários com este email")

            # Teste 4: Listar todos os usuários
            self.stdout.write("📋 Testando listagem de usuários...")
            all_users = User.find().all()
            self.stdout.write(f"✅ Total de usuários: {len(all_users)}")

            # Teste 5: Atualizar usuário
            self.stdout.write("✏️ Testando atualização...")
            test_user.email = "teste_atualizado@exemplo.com"
            test_user.save()
            self.stdout.write("✅ Usuário atualizado com sucesso!")

            # Teste 6: Deletar usuário
            self.stdout.write("🗑️ Testando remoção...")
            test_user.delete(test_user.pk)
            self.stdout.write("✅ Usuário removido com sucesso!")

            self.stdout.write(
                self.style.SUCCESS(
                    "🎉 Todos os testes passaram! Redis-OM está funcionando perfeitamente."
                )
            )

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Erro durante os testes: {e!s}"))
            raise
