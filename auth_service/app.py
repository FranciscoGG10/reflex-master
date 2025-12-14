from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Base de datos en memoria (se borra si reinicias el contenedor)
# Iniciamos con un usuario de prueba
users_db = {"player1": "123"}

class UserData(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(data: UserData):
    if data.username in users_db and users_db[data.username] == data.password:
        return {"ok": True, "user": data.username}
    raise HTTPException(status_code=401, detail="Credenciales inválidas")

@app.post("/register")
def register(data: UserData):
    if data.username in users_db:
        raise HTTPException(status_code=400, detail="El usuario ya existe")
    # Guardamos el usuario
    users_db[data.username] = data.password
    return {"ok": True, "message": "Usuario registrado exitosamente"}