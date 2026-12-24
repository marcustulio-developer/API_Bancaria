from pydantic import BaseModel, Field
# Definição dos modelos de dados da API

class Usuario(BaseModel):
    nome: str = Field(min_length=2)

class UsuarioAtualizacao(BaseModel):
    nome: str = Field(min_length=2)

class UsuarioResposta(BaseModel):
    id: int
    nome: str

class ListaUsuariosResposta(BaseModel):
    usuarios: list[UsuarioResposta]