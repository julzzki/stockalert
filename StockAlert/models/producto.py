class Producto:

    def __init__(
        self,
        id_producto=None,
        codigo="",
        nombre="",
        categoria_id=None,
        proveedor_id=None
    ):

        self.id_producto=id_producto
        self.codigo=codigo
        self.nombre=nombre
        self.categoria_id=categoria_id
        self.proveedor_id=proveedor_id