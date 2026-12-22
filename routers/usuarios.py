from fastapi import APIRouter, HTTPException, status, Depends

from schemas import Usuario, UsuarioAtualizacao, UsuarioResposta, ListaUsuariosResposta

from banco import(
    listar_usuarios,
    inserir_usuario,
    buscar_usuario as buscar_usuario_db,
    atualizar_usuario,
    buscar_usuario_por_nome,
    excluir_usuario as excluir_usuario_db
)

from conexao import obter_conexao

router = APIRouter(prefix="/usuarios")

@router.get("/", response_model=ListaUsuariosResposta)
def obter_usuarios(conexao = Depends(obter_conexao)):

    usuarios = listar_usuarios(conexao)

    return {"usuarios": usuarios}

@router.get("/{id}", response_model=UsuarioResposta)
def buscar_usuario(id: int, conexao = Depends(obter_conexao)):

    if id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O ID deve ser maior que zero."
        )

    usuario = buscar_usuario_db(conexao, id)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado."
        )

    return usuario

@router.post("/", response_model=UsuarioResposta, status_code=status.HTTP_201_CREATED)
def cadastrar_usuario(
    usuario: Usuario,
    conexao = Depends(obter_conexao)
):

    usuario.nome = usuario.nome.strip()

    if len(usuario.nome) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O nome deve ter pelo menos dois caracteres."
        )

    novo_id = inserir_usuario(conexao, usuario.nome)

    return {
        "id": novo_id,
        "nome": usuario.nome
    }

@router.put("/{id}", response_model=UsuarioResposta)
def atualizar_usuario_endpoint(
    id: int,
    usuario: UsuarioAtualizacao,
    conexao = Depends(obter_conexao) 
):

    if id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O ID deve ser maior que zero."
        )

    usuario.nome = usuario.nome.strip()

    if len(usuario.nome) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O nome deve ter pelo menos dois caracteres."
        )

    usuario_existente = buscar_usuario_db(conexao, id)

    if usuario_existente is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado."
        )

    nome_existente = buscar_usuario_por_nome(conexao, usuario.nome)

    if nome_existente is not None and nome_existente["id"] != id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Nome já cadastrado."
        )

    atualizar_usuario(conexao, id, usuario.nome)

    return {
        "id": id,
        "nome": usuario.nome
    }

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
def excluir_usuario(id: int, conexao = Depends(obter_conexao)):

    if id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O ID deve ser maior que zero."
        )

    usuario_existente = buscar_usuario_db(conexao, id)

    if usuario_existente is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado."
        )

    excluir_usuario_db(conexao, id)

    return
# Nossa próxima etapa será aprofundar a organização dos 
# schemas e as responsabilidades de cada modelo.