def criar_tabela(conexao):

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            nome TEXT NOT NULL
        )
    """)

    conexao.commit()

def listar_usuarios(conexao):

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM usuarios")

    usuarios = cursor.fetchall()

    return [dict(usuario) for usuario in usuarios]

def buscar_usuario(conexao, id_usuario):

    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE id = %s",
        (id_usuario,)
    )

    usuario = cursor.fetchone()

    if usuario is None:
        return None

    return dict(usuario)

def buscar_usuario_por_nome(conexao, nome):

    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE nome = %s",
        (nome,)
    )

    usuario = cursor.fetchone()

    if usuario is None:
        return None

    return dict(usuario)

def atualizar_usuario(conexao, id_usuario, nome):

    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE usuarios
        SET nome = %s
        WHERE id = %s
    """, (nome, id_usuario))

    conexao.commit()

def inserir_usuario(conexao, nome):

    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO usuarios (nome) VALUES (%s) RETURNING id",
        (nome,)
    )

    id_usuario = cursor.fetchone()["id"]

    conexao.commit()

    return id_usuario

def excluir_usuario(conexao, id_usuario):

    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM usuarios WHERE id = %s",
        (id_usuario,)
    )

    conexao.commit()