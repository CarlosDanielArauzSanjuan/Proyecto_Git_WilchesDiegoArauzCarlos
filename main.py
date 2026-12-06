from opciones import listar_gastos, ver_total

def mostrar_menu():
    print()
    print("==========================================")
    print(" MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS (v1.0)")
    print("==========================================")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("==========================================")

####################### FUNCION REGISTRAR GASTO #######################
def registrar_gasto(gastos):
    # Recibe la lista "gastos" donde se guardan todos los gastos registrados.
    # Pide los tres datos al usuario y agrega un gasto nuevo a esa lista.

    descripcion = input("Descripción: ")
    categoria = input("Categoría: ")

    # int() convierte el texto escrito a número entero.
    # Por ahora, si el usuario escribe letras el programa falla; la
    # validación se hará después en la rama fix/validar-valor.
    valor = int(input("Valor: "))

    # Cada gasto es un diccionario con tres claves. Los nombres de las
    # claves (descripcion, categoria, valor) deben mantenerse iguales,
    # porque las funciones de listar y total las usan para leer los datos.
    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor,
    }

    # append() agrega el gasto al final de la lista.
    gastos.append(gasto)
    print()
    print(f'Gasto "{descripcion}" registrado correctamente.')

def main():
    # Lista donde se guardan todos los gastos mientras el programa está abierto.
    gastos = []

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        print()

        if opcion == "1":
            registrar_gasto(gastos)
        elif opcion == "2":
            listar_gastos(gastos)
        elif opcion == "3":
            ver_total(gastos)
        elif opcion == "4":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

        # Pausa para que el resultado no quede tapado por el menú siguiente.
        input("\nPresione Enter para volver al menú...")


if __name__ == "__main__":
    main()