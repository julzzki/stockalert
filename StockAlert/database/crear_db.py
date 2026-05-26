from conexion import conectar

cnn = conectar()
cursor = cnn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS categorias(
    id_categoria INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS proveedores(
    id_proveedor INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    telefono TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS productos(
    id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT,
    nombre TEXT,
    categoria_id INTEGER,
    proveedor_id INTEGER,

    FOREIGN KEY(categoria_id)
    REFERENCES categorias(id_categoria),

    FOREIGN KEY(proveedor_id)
    REFERENCES proveedores(id_proveedor)
)
""")

cnn.commit()
cnn.close()

print("BD creada")