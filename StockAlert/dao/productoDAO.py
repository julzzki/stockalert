from database.conexion import conectar
from models.producto import Producto


class ProductoDAO:

    def insertar(self, producto):

        cnn = conectar()
        cursor = cnn.cursor()

        sql = """
        INSERT INTO productos
        (codigo,nombre,categoria_id,proveedor_id)

        VALUES(?,?,?,?)
        """

        cursor.execute(
            sql,
            (
                producto.codigo,
                producto.nombre,
                producto.categoria_id,
                producto.proveedor_id
            )
        )

        cnn.commit()
        cnn.close()

        print("Producto registrado")


    def listar(self):

        cnn = conectar()
        cursor = cnn.cursor()

        cursor.execute("""
        SELECT * FROM productos
        """)

        datos = cursor.fetchall()

        cnn.close()

        return datos


    def actualizar(self,id_producto,nuevo_nombre):

        cnn=conectar()
        cursor=cnn.cursor()

        cursor.execute(
            """
            UPDATE productos
            SET nombre=?
            WHERE id_producto=?
            """,
            (nuevo_nombre,id_producto)
        )

        cnn.commit()
        cnn.close()

        print("Actualizado")


    def eliminar(self,id_producto):

        cnn=conectar()
        cursor=cnn.cursor()

        cursor.execute(
            """
            DELETE FROM productos
            WHERE id_producto=?
            """,
            (id_producto,)
        )

        cnn.commit()
        cnn.close()

        print("Eliminado")