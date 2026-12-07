def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Clasifica el nivel de compromiso según duración (en segundos) y número de clics:
    - 'Alto': duración > 180 y clics > 8
    - 'Bajo': duración < 60 o clics < 3
    - 'Medio': en cualquier otro caso
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    if duracion < 60 or clics < 3:
        return "Bajo"
    return "Medio"


def validar_entero_no_negativo(mensaje: str) -> int:
    """Solicita un entero >= 0 manejando errores de entrada."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intenta de nuevo.")
                continue
            return valor
        except ValueError:
            print("Error: debes ingresar un número entero válido.")


def agregar_sesiones_manual(sesiones: list[list]) -> None:
    """Permite agregar nuevas sesiones a la matriz validando los datos."""
    cantidad = validar_entero_no_negativo(
        "\n¿Cuántas sesiones deseas agregar manualmente? (0 para omitir): "
    )

    for i in range(1, cantidad + 1):
        print(f"\n--- Registro de sesión #{i} ---")
        id_cliente = input("ID del cliente: ").strip() or f"CLI-{len(sesiones) + 1:02d}"
        duracion = validar_entero_no_negativo("Duración de la sesión (segundos): ")
        clics = validar_entero_no_negativo("Número de clics: ")
        sesiones.append([id_cliente, duracion, clics])


def mostrar_informe_compromiso(sesiones: list[list]) -> None:
    """Valida cada fila de la matriz y genera un informe tabular con resumen."""
    if not sesiones:
        print("\nNo hay sesiones registradas para evaluar.")
        return

    print("\n" + "=" * 54)
    print("        INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 54)
    print(f"{'ID CLIENTE':<15} | {'DURACIÓN':>9} | {'CLICS':>6} | {'COMPROMISO'}")
    print("-" * 54)

    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    for indice, fila in enumerate(sesiones, start=1):
        try:
            id_cliente, duracion, clics = fila
            duracion = int(duracion)
            clics = int(clics)

            if duracion < 0 or clics < 0:
                raise ValueError("Valores negativos en la sesión.")

            nivel = clasificar_compromiso(duracion, clics)
            conteo[nivel] += 1
            print(f"{id_cliente:<15} | {duracion:>7} s | {clics:>6} | {nivel}")

        except (ValueError, TypeError) as error:
            print(f"[Fila {indice}] Datos inválidos omitidos ({error})")

    print("-" * 54)
    print(f"Resumen -> Alto: {conteo['Alto']} | Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}")
    print("=" * 54)


def main() -> None:
    matriz_sesiones = [
        ["CLI-01", 240, 12],
        ["CLI-02", 45, 5],
        ["CLI-03", 120, 6],
        ["CLI-04", 190, 2],
        ["CLI-05", 300, 15],
        ["CLI-06", 90, 4],
    ]

    print("=== SISTEMA DE EVALUACIÓN DE COMPROMISO (FASE 5) ===")
    opcion = input("¿Deseas agregar sesiones por teclado? (s/n): ").strip().lower()
    if opcion == "s":
        agregar_sesiones_manual(matriz_sesiones)

    mostrar_informe_compromiso(matriz_sesiones)


if __name__ == "__main__":
    main()