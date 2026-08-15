from typing import List, Set, Tuple, Dict, Optional, Callable
from modelos.producto import Producto
from modelos.usuario import Usuario

class Restaurante:
    """Servicio encargado de administrar las colecciones y logica del sistema."""

    def __init__(self) -> None:
        # Listas para manejar colecciones dinamicas de objetos
        self._productos: List[Producto] = []
        self._usuarios: List[Usuario] = []

    # --- Operaciones de Productos ---

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un producto evitando codigos duplicados."""
        if self.buscar_producto_por_codigo(producto.codigo) is not None:
            return False
        self._productos.append(producto)
        return True

    def buscar_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        """Busca un producto por su codigo."""
        for prod in self._productos:
            if prod.codigo == codigo:
                return prod
        return None

    def actualizar_producto(self, codigo: str, nombre: str, categoria: str, precio: float) -> bool:
        """Actualiza la informacion de un producto existente."""
        prod = self.buscar_producto_por_codigo(codigo)
        if prod:
            prod.nombre = nombre
            prod.categoria = categoria
            prod.precio = precio
            return True
        return False

    def eliminar_producto(self, codigo: str) -> bool:
        """Elimina un producto por su codigo."""
        prod = self.buscar_producto_por_codigo(codigo)
        if prod:
            self._productos.remove(prod)
            return True
        return False

    def obtener_productos(self) -> List[Producto]:
        """Retorna la lista de productos (copia superficial para no exponer la lista interna directamente)."""
        return list(self._productos)

    # --- Operaciones de Usuarios ---

    def registrar_usuario(self, usuario: Usuario) -> bool:
        """Registra un usuario evitando identificaciones duplicadas."""
        if self.buscar_usuario_por_id(usuario.identificacion) is not None:
            return False
        self._usuarios.append(usuario)
        return True

    def buscar_usuario_por_id(self, identificacion: str) -> Optional[Usuario]:
        """Busca un usuario por su identificacion."""
        for usr in self._usuarios:
            if usr.identificacion == identificacion:
                return usr
        return None

    def obtener_usuarios(self) -> List[Usuario]:
        """Retorna la lista de usuarios."""
        return list(self._usuarios)

    # --- Uso de Conjuntos (set) ---

    def obtener_categorias_unicas(self) -> Set[str]:
        """Retorna un conjunto con las categorias unicas de los productos registrados."""
        return {prod.categoria for prod in self._productos}