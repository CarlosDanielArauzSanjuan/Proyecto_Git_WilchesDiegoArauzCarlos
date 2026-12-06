def mostrar_menu():
    print("==========================================")
    print(" MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS(Version basica)")
    print("==========================================")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("==========================================")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("Función pendiente: registrar gasto")
        elif opcion == "2":
            print("Función pendiente: listar gastos")
        elif opcion == "3":
            print("Función pendiente: ver total gastado")
        elif opcion == "4":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()