import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL não foi encontrada no arquivo .env")


def obter_conexao():
    
    conexao = psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    )

    try:
        yield conexao

    finally:
        conexao.close