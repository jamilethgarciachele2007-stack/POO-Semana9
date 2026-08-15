from typing import Dict, Tuple, Callable
from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


def solicitar_texto(mensaje: str) -> str:
    """Solicita texto al usuario validando que no quede vacio."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print(" Error: El campo no puede estar vacio.")


def solicitar_numero_positivo(mensaje: str) -> float:
    """Solicita un numero positivo con manejo de excepciones."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            print(" Error: El valor debe ser mayor o igual a 0.")
        except ValueError:
            print(" Error: Ingrese un numero valido.")


def ejecutar_registrar_producto(servicio: Restaurante) -> None:
    print("\n--- REGISTRAR PRODUCTO ---")
    codigo = solicitar_texto("Codigo del producto: ")
    nombre = solicitar_texto("Nombre del producto: ")
    categoria = solicitar_texto("Categoria: ")
    precio = solicitar_numero_positivo("Precio ($): ")

    nuevo_producto = Producto(codigo, nombre, categoria, precio)
    if servicio.registrar_producto(nuevo_producto):
        print(" Producto registrado exitosamente.")
    else:
        print(" Error: Ya existe un producto con ese codigo.")


def ejecutar_buscar_producto(servicio: Restaurante) -> None:
    print("\n--- BUSCAR PRODUCTO ---")
    codigo = solicitar_texto("Ingrese el codigo del producto a buscar: ")
    producto = servicio.buscar_producto_por_codigo(codigo)
    if producto:
        print(f"Producto encontrado: {producto}")
    else:
        print(" Producto no encontrado.")


def ejecutar_actualizar_producto(servicio: Restaurante) -> None:
    print("\n--- ACTUALIZAR PRODUCTO ---")
    codigo = solicitar_texto("Ingrese el codigo del producto a actualizar: ")
    if servicio.buscar_producto_por_codigo(codigo) is None:
        print(" Error: No existe un producto con ese codigo.")
        return

    nombre = solicitar_texto("Nuevo nombre: ")
    categoria = solicitar_texto("Nueva categoria: ")
    precio = solicitar_numero_positivo("Nuevo precio ($): ")

    if servicio.actualizar_producto(codigo, nombre, categoria, precio):
        print(" Producto actualizado correctamente.")


def ejecutar_eliminar_producto(servicio: Restaurante) -> None:
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = solicitar_texto("Ingrese el codigo del producto a eliminar: ")
    if servicio.eliminar_producto(codigo):
        print(" Producto eliminado correctamente.")
    else:
        print(" Error: No se encontro el producto.")


def ejecutar_listar_productos(servicio: Restaurante) -> None:
    print("\n--- LISTA DE PRODUCTOS ---")
    productos = servicio.obtener_productos()
    if not productos:
        print("No hay productos registrados.")
    else:
        for prod in productos:
            print(f"- {prod}")


def ejecutar_registrar_usuario(servicio: Restaurante) -> None:
    print("\n--- REGISTRAR USUARIO ---")
    identificacion = solicitar_texto("Identificacion (ID/Cedula): ")
    nombre = solicitar_texto("Nombre completo: ")
    correo = solicitar_texto("Correo electronico: ")

    nuevo_usuario = Usuario(identificacion, nombre, correo)
    if servicio.registrar_usuario(nuevo_usuario):
        print(" Usuario registrado exitosamente.")
    else:
        print(" Error: Ya existe un usuario con esa identificacion.")


def ejecutar_listar_usuarios(servicio: Restaurante) -> None:
    print("\n--- LISTA DE USUARIOS ---")
    usuarios = servicio.obtener_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
    else:
        for usr in usuarios:
            print(f"- {usr}")


def ejecutar_mostrar_categorias(servicio: Restaurante) -> None:
    print("\n--- CATEGORIAS DISPONIBLES ---")
    categorias = servicio.obtener_categorias_unicas()
    if not categorias:
        print("No hay categorias disponibles (registre productos primero).")
    else:
        for cat in categorias:
            print(f"- {cat}")


def main() -> None:
    servicio = Restaurante()

    # USO DE TUPLA: Opciones fijas del menu principal
    OPCIONES_MENU: Tuple[str, ...] = (
        "1. Registrar producto",
        "2. Buscar producto",
        "3. Actualizar producto",
        "4. Eliminar producto",
        "5. Listar productos",
        "6. Registrar usuario",
        "7. Listar usuarios",
        "8. Mostrar categorias",
        "9. Salir"
    )

    # USO DE DICCIONARIO: Asociacion entre opcion de menu y funcion ejecutadora
    mapa_acciones: Dict[str, Callable[[Restaurante], None]] = {
        "1": ejecutar_registrar_producto,
        "2": ejecutar_buscar_producto,
        "3": ejecutar_actualizar_producto,
        "4": ejecutar_eliminar_producto,
        "5": ejecutar_listar_productos,
        "6": ejecutar_registrar_usuario,
        "7": ejecutar_listar_usuarios,
        "8": ejecutar_mostrar_categorias,
    }

    while True:
        print("\n" + "=" * 35)
        print("     SISTEMA DE RESTAURANTE     ")
        print("=" * 35)
        for opcion in OPCIONES_MENU:
            print(opcion)
        print("-" * 35)

        opcion_seleccionada = input("Seleccione una opcion (1-9): ").strip()

        if opcion_seleccionada == "9":
            print("\nGracias por usar el sistema. ¡Hasta luego!")
            break
        elif opcion_seleccionada in mapa_acciones:
            mapa_acciones[opcion_seleccionada](servicio)
        else:
            print(" Opcion no valida. Por favor, seleccione un numero del 1 al 9.")


if __name__ == "__main__":
    main()