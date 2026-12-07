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
            f"{numero}. Descripción: {gasto['descripcion']} | "
            f"Categoría: {gasto['categoria']} | "
            f"Valor: {formatear_valor(gasto['valor'])}"
        )

def ver_total(gastos):
    """Opción 3: muestra la cantidad de gastos y el total gastado."""
    total = -sum(gasto["valor"] for gasto in gastos)
    print("\n--- TOTAL GASTADO ---")
    print(f"Gastos registrados: {len(gastos)}")
    print(f"Total gastado: {formatear_valor(total)}")