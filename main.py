from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import mysql.connector
import os
from dotenv import load_dotenv

# 1. Cargamos las variables del archivo .env (donde está tu password)
load_dotenv()

app = FastAPI()

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Función para conectar a la base de datos
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME")
    )

@app.get("/cards")
def obtener_datos():
    try:
        # 3. Abrimos la conexión
        conn = get_db_connection()
        # dictionary=True hace que los datos vengan listos como en tu JSON
        cursor = conn.cursor(dictionary=True)
        
        # 4. Traemos los datos de la tabla cards
        cursor.execute("SELECT name, link FROM cards")
        resultado = cursor.fetchall()
        
        return resultado
    except Exception as e:
        return {"error": str(e)}
    finally:
        # 5. Cerramos la conexión siempre
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()