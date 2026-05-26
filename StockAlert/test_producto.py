from dao.productoDAO import ProductoDAO
from models.producto import Producto


dao=ProductoDAO()

producto=Producto(
    codigo="P001",
    nombre="Leche Gloria",
    categoria_id=1,
    proveedor_id=1
)

dao.insertar(producto)

print(dao.listar())