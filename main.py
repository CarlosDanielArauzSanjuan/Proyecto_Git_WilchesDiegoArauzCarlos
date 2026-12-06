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
    
    # strip() quita espacios al inicio y al final; capitalize() deja la primera
    # letra en mayúscula y el resto en minúscula. Así "comida", "COMIDA" y
    # " Comida " se guardan todas como "Comida".
    categoria = input("Categoría: ").strip().capitalize()

    # Se repite la pregunta hasta que el valor sea un número entero mayor que cero.
    # int() convierte el texto a número; si no se puede, lanza ValueError.
    while True:
        texto_valor = input("Valor: ")
        try:
            valor = int(texto_valor)
        except ValueError:
            print("Formato de valor incorrecto.")
            continue
        if valor <= 0:
            print("Valor no válido: debe ser mayor que cero.")
            continue
        break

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
    # Guarda el gasto en gastos.txt con el formato descripcion;categoria;valor.
    with open("gastos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{descripcion};{categoria};{valor}\n")
        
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