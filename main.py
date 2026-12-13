import os
import sys


def leer_inventario(nombre_archivo):
    """Lee el archivo .inv, valida su formato e imprime su contenido en consola."""
    try:
        if not os.path.exists(nombre_archivo):
            raise FileNotFoundError(
                f"El archivo '{nombre_archivo}' no existe en el directorio actual."
            )

        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()

            if not lineas:
                print("\n[AVISO] El archivo se encuentra vacío.")
                return

            print("\n" + "=" * 65)
            print(
                f"{'PRODUCTO':<22} | {'CANT.':<6} | {'PRECIO':<10} | {'UBICACIÓN':<15}"
            )
            print("=" * 65)

            for num_linea, linea in enumerate(lineas, start=1):
                linea_limpia = linea.strip()
                if not linea_limpia:
                    continue

                datos = linea_limpia.split(";")
                if len(datos) != 4:
                    print(
                        f"[Error de formato en línea {num_linea}]: {linea_limpia}"
                    )
                    continue

                producto, cantidad, precio, ubicacion = datos
                print(
                    f"{producto:<22} | {cantidad:<6} | Q{float(precio):<9.2f} | {ubicacion:<15}"
                )

            print("=" * 65 + "\n")

    except FileNotFoundError as e:
        print(f"\n[ERROR]: {e}")
        print(
            "Asegúrese de que 'inventario.inv' esté en la misma carpeta que este programa.\n"
        )
    except PermissionError:
        print(
            f"\n[ERROR]: No tiene permisos de lectura para acceder a '{nombre_archivo}'.\n"
        )
    except ValueError:
        print(
            "\n[ERROR]: Uno de los precios o cantidades en el archivo no es un número válido.\n"
        )
    except Exception as e:
        print(f"\n[ERROR INESPERADO]: Ocurrió un problema al leer el archivo: {e}\n")


def mostrar_menu():
    """Muestra el menú interactivo en bucle hasta que el usuario decida salir."""
    archivo_inv = "inventario.inv"

    while True:
        print("--- SISTEMA DE GESTIÓN DE INVENTARIO ---")
        print("1. Leer archivo .inv e imprimir su contenido.")
        print("2. Salir.")

        try:
            opcion = input("\nSeleccione una opción (1-2): ").strip()

            if opcion == "1":
                leer_inventario(archivo_inv)
            elif opcion == "2":
                print("\nSaliendo del programa... ¡Hasta luego!")
                sys.exit(0)
            else:
                print(
                    "\n[OPCIÓN INVÁLIDA]: Por favor, ingrese únicamente '1' o '2'.\n"
                )

        except KeyboardInterrupt:
            print("\n\n[INTERRUMPIDO]: Se detectó cierre manual. Saliendo de forma segura...")
            sys.exit(0)


if __name__ == "__main__":
    mostrar_menu()