from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

# Conexión a la base de datos
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

@app.get("/")
def home():
    return {"mensaje": "API funcionando correctamente 🚀"}

@app.get("/puntos")
def obtener_puntos(categoria: str = None):
    cur = conn.cursor()
    
    if categoria:
        cur.execute(
            "SELECT id, nombre, categoria FROM puntos WHERE categoria = %s;",
            (categoria,)
        )
    else:
        cur.execute("SELECT id, nombre, categoria FROM puntos;")
    
    datos = cur.fetchall()
    return datos

@app.get("/puntos-cercanos")
def puntos_cercanos(lat: float, lon: float, radio: int):
    cur = conn.cursor()
    query = """
    SELECT nombre, categoria
    FROM puntos
    WHERE ST_DWithin(
        ubicacion,
        ST_SetSRID(ST_MakePoint(%s, %s), 4326),
        %s
    );
    """
    cur.execute(query, (lon, lat, radio))
    resultados = cur.fetchall()
    return resultados
