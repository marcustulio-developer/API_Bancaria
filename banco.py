def criar_tabela(conexao):

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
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
        "SELECT * FROM usuarios WHERE id = ?",
        (id_usuario,)
    )

    usuario = cursor.fetchone()

    if usuario is None:
        return None

    return dict(usuario)

def buscar_usuario_por_nome(conexao, nome):

    cursor = conexao.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE nome = ?",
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
        SET nome = ?
        WHERE id = ?
    """, (nome, id_usuario))

    conexao.commit()

def inserir_usuario(conexao, nome):

    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO usuarios (nome) VALUES (?)",
        (nome,)
    )

    conexao.commit()

    return cursor.lastrowid

def excluir_usuario(conexao, id_usuario):

    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM usuarios WHERE id = ?",
        (id_usuario,)
    )

    conexao.commit()