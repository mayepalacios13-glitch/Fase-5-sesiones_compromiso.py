def clasificar_compromiso(duracion_segundos: int, numero_clics: int) -> str:
    """Calcula el nivel de compromiso según duración (s) y número de clics."""
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones: list) -> None:
    """Recorre la matriz de sesiones e imprime el informe de compromiso."""
    print("=== INFORME DE NIVEL DE COMPROMISO POR SESIÓN ===")
    print(f"{'ID Cliente':<12} | {'Duración (s)':<14} | {'Clics':<8} | {'Compromiso'}")
    print("-" * 55)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} | {duracion:<14} | {clics:<8} | {nivel}")


def main() -> None:
    # Matriz inicial con al menos 5 sesiones: [ID_Cliente, Duracion_seg, Num_Clics]
    matriz_sesiones = [
        ["CLI-001", 240, 12],  # Alto (>180 s y >8 clics)
        ["CLI-002", 45, 10],    # Bajo (<60 s)
        ["CLI-003", 120, 2],    # Bajo (<3 clics)
        ["CLI-004", 150, 6],    # Medio (ni Alto ni Bajo)
        ["CLI-005", 300, 9],    # Alto (>180 s y >8 clics)
        ["CLI-006", 90, 5],     # Medio
    ]

    generar_informe(matriz_sesiones)


if __name__ == "__main__":
    main()