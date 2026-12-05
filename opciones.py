def formatear_valor(valor):
    return "$" + f"{valor:,.0f}".replace(",", ".")

def listar_gastos(gastos):
    """Opción 2: muestra todos los gastos registrados."""
    print("\n--- LISTA DE GASTOS ---")
    if not gastos:
        print("Aún no hay gastos registrados.")
        return
    for numero, gasto in enumerate(gastos, start=1):
        print(
            f"{numero}. {gasto['descripcion']} | "
            f"{gasto['categoria']} | {formatear_valor(gasto['valor'])}"
        )