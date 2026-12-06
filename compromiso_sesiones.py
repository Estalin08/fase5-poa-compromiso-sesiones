# Fase 5 - Evaluación Final POA - Problema 1
# Nivel de compromiso de sesiones de clientes


def clasificar_compromiso(duracion, clics):
    """Retorna 'Alto', 'Bajo' o 'Medio' según duración (s) y número de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz e imprime el ID del cliente y su clasificación."""
    print("=" * 34)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 34)
    print(f"{'ID Cliente':<12}{'Compromiso':<10}")
    print("-" * 34)
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<10}")


def main():
    # Matriz: [ID del cliente, duración (segundos), número de clics]
    sesiones = [
        [1001, 240, 12],
        [1002, 45, 10],
        [1003, 120, 5],
        [1004, 200, 2],
        [1005, 90, 9],
        [1006, 181, 9],
        [1007, 60, 3],
        [1008, 180, 8],
    ]
    mostrar_informe(sesiones)


main()
