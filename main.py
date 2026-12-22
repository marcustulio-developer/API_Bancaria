from fastapi import FastAPI
from routers import usuarios


app = FastAPI()


app.include_router(usuarios.router)


@app.get("/")
def inicio():
    return {"mensagem": "API funcionando!"}