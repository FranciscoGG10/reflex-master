from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import redis
import os

app = FastAPI()

# Configuración CORS para permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Conexión a Redis (usamos el nombre del servicio en docker-compose como host)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis-db"), port=6379, db=0)

@app.get("/ranking")
def get_ranking():
    # Obtener el top 10 (Redis guarda ordenado)
    # ZRANGE devuelve de menor a mayor (tiempos más bajos son mejores)
    top = r.zrange("scores", 0, 9, withscores=True)
    return [{"name": name.decode('utf-8'), "time": score} for name, score in top]

@app.post("/score")
def add_score(name: str, time_ms: int):
    # Guardar en Redis. ZADD mantiene el orden.
    r.zadd("scores", {name: time_ms})
    return {"message": "Score guardado"}