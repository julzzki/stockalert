import sqlite3
import os

def conectar():

    ruta_actual = os.path.dirname(os.path.abspath(__file__))

    ruta_db = os.path.join(
        ruta_actual,
        "inventario.db"
    )

    conexion = sqlite3.connect(ruta_db)

    return conexion