from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI

from app.urls import router

# Cria a instância da API principal
api = NinjaAPI(title="Minha API com Django Ninja e Docker", version="1.0.0")

api.add_router("app/", router)


# Exemplo de Endpoint Simples (Teste)
@api.get("/hello")
def hello_world(request):
    """Endpoint simples para testar se a API está funcionando."""
    return {"message": "Hello, Docker e Django Ninja!"}


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", api.urls),
]
