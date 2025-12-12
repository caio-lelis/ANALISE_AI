import os 

from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.usuario_geral import endpoint as endpoint_usuario_geral
from src.usuario_politico import endpoint as politico_endpoint
from src.usuario_admin import endpoint as admin_endpoint

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:8081",
    "http://localhost:3000",
    "http://localhost:8088",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Minha API",
        version="1.0.0",
        description="API com autenticação separada para usuários gerais e admins",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "UsuarioAuth": {
            "type": "oauth2",
            "flows": {
                "password": {
                    "tokenUrl": "/api/usuarios/login",
                    "scopes": {}
                }
            }
        },
        "AdminAuth": {
            "type": "oauth2",
            "flows": {
                "password": {
                    "tokenUrl": "/api/admin/login",
                    "scopes": {}
                }
            }
        }
    }
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

app.include_router(endpoint_usuario_geral.router , prefix="/api" , tags=["Usuário Geral"])
app.include_router(politico_endpoint.router , prefix="/api" , tags=["politicos"])
app.include_router(admin_endpoint.router , prefix="/api" , tags=["Admin"])


@app.get("/")
async def root():
    return {"message": "API is running"}
