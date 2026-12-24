import sqlite3

# Gerenciamento das conexões com o banco de dados
def obter_conexao():

    conexao = sqlite3.connect(
        "banco.db",
        check_same_thread=False
    )

    conexao.row_factory = sqlite3.Row

    try:
        yield conexao

    finally:
        conexao.close()