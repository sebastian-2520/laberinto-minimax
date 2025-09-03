import random

# -------------------------------
# NIVELES DEL JUEGO
# -------------------------------
niveles = [
    [
        ["#", "#", "#", "#", "#", "#", "#", "#"],
        ["#", "R", " ", " ", " ", " ", "Q", "#"],
        ["#", " ", "#", "#", " ", "#", " ", "#"],
        ["#", " ", " ", " ", " ", " ", " ", "#"],
        ["#", " ", "#", " ", "#", "#", " ", "#"],
        ["#", " ", "#", " ", " ", " ", " ", "#"],
        ["#", "G", " ", " ", " ", "#", " ", "#"],
        ["#", "#", "#", "#", "#", "#", "#", "#"],
    ],
    [
        ["#", "#", "#", "#", "#", "#", "#", "#"],
        ["#", "R", " ", " ", "Q", " ", " ", "#"],
        ["#", " ", "#", "#", " ", "#", " ", "#"],
        ["#", " ", " ", " ", " ", " ", " ", "#"],
        ["#", " ", "#", " ", "#", "#", " ", "#"],
        ["#", "Q", "#", " ", " ", " ", " ", "#"],
        ["#", "G", " ", " ", " ", "#", " ", "#"],
        ["#", "#", "#", "#", "#", "#", "#", "#"],
    ]
]

# -------------------------------
# FUNCIONES BASE
# -------------------------------
def mostrar_laberinto(laberinto):
    for fila in laberinto:
        print(" ".join(fila))
    print()

def encontrar(laberinto, simbolo):
    for i, fila in enumerate(laberinto):
        for j, val in enumerate(fila):
            if val == simbolo:
                return (i, j)
    return None

def encontrar_todos(laberinto, simbolo):
    """Devuelve todas las posiciones de un símbolo (ej: todos los quesos Q)"""
    posiciones = []
    for i, fila in enumerate(laberinto):
        for j, val in enumerate(fila):
            if val == simbolo:
                posiciones.append((i, j))
    return posiciones

movs = [(-1,0), (1,0), (0,1), (0,-1)]

def movimientos_validos(laberinto, pos):
    posibles = []
    for dx, dy in movs:
        x, y = pos[0] + dx, pos[1] + dy
        if laberinto[x][y] in [" ", "Q"]:
            posibles.append((x, y))
    return posibles

def heuristica(raton, gato, quesos):
    # Tomamos el queso más cercano al ratón
    dist_raton_queso = min(abs(raton[0]-q[0])+abs(raton[1]-q[1]) for q in quesos)
    dist_gato_raton = abs(raton[0]-gato[0]) + abs(raton[1]-gato[1])
    return -dist_raton_queso + dist_gato_raton

# -------------------------------
# ALGORITMO MINIMAX
# -------------------------------
def minimax(laberinto, raton, gato, quesos, depth, turno_raton):
    if raton in quesos:
        return 9999  # ratón ganó
    if raton == gato:
        return -9999  # gato ganó
    if depth == 0:
        return heuristica(raton, gato, quesos)

    if turno_raton:  # mueve el ratón
        mejor = -99999
        for mov in movimientos_validos(laberinto, raton):
            val = minimax(laberinto, mov, gato, quesos, depth-1, False)
            mejor = max(mejor, val)
        return mejor
    else:  # mueve el gato
        peor = 99999
        for mov in movimientos_validos(laberinto, gato):
            val = minimax(laberinto, raton, mov, quesos, depth-1, True)
            peor = min(peor, val)
        return peor

def mejor_movimiento(laberinto, raton, gato, quesos, turno_raton):
    if turno_raton:
        mejor = -99999
        best_move = raton
        for mov in movimientos_validos(laberinto, raton):
            val = minimax(laberinto, mov, gato, quesos, 3, False)
            if val > mejor:
                mejor = val
                best_move = mov
        return best_move
    else:
        peor = 99999
        best_move = gato
        for mov in movimientos_validos(laberinto, gato):
            val = minimax(laberinto, raton, mov, quesos, 3, True)
            if val < peor:
                peor = val
                best_move = mov
        return best_move

# -------------------------------
# JUEGO PRINCIPAL
# -------------------------------
def jugar(laberinto):
    raton = encontrar(laberinto, "R")
    gato = encontrar(laberinto, "G")
    quesos = encontrar_todos(laberinto, "Q")

    eleccion = input("¿Quieres jugar como Ratón (R) o Gato (G)? ").upper()
    jugador_raton = (eleccion == "R")
    velocidad_raton = 1  # ratón empieza con 1 movimiento por turno

    mostrar_laberinto(laberinto)

    while True:
        if jugador_raton:
            # Turno del ratón (jugador)
            for _ in range(velocidad_raton):  # si agarró queso, puede moverse más veces
                mov = input("Tu movimiento (WASD): ").upper()
                dx, dy = 0, 0
                if mov == "W": dx, dy = -1, 0
                elif mov == "S": dx, dy = 1, 0
                elif mov == "A": dx, dy = 0, -1
                elif mov == "D": dx, dy = 0, 1
                else:
                    print("Movimiento inválido.")
                    continue

                nuevo = (raton[0]+dx, raton[1]+dy)
                if laberinto[nuevo[0]][nuevo[1]] in [" ", "Q"]:
                    laberinto[raton[0]][raton[1]] = " "
                    raton = nuevo
                    laberinto[raton[0]][raton[1]] = "R"
                else:
                    print("¡Chocaste con una pared!")
                    continue

                if raton in quesos:
                    print("🐭 ¡Agarraste un queso! 🧀 +1 de velocidad")
                    quesos.remove(raton)
                    velocidad_raton += 1

                if raton == gato:
                    mostrar_laberinto(laberinto)
                    print("🐱 El gato te atrapó 😿")
                    return
                if not quesos:  # si ya no quedan quesos
                    mostrar_laberinto(laberinto)
                    print("🐭 ¡Ganaste! Comiste todos los quesos 🧀")
                    return

            # Turno de la IA (gato)
            laberinto[gato[0]][gato[1]] = " "
            gato = mejor_movimiento(laberinto, raton, gato, quesos, False)
            laberinto[gato[0]][gato[1]] = "G"

        else:
            # Turno del gato (jugador)
            mov = input("Tu movimiento (WASD): ").upper()
            dx, dy = 0, 0
            if mov == "W": dx, dy = -1, 0
            elif mov == "S": dx, dy = 1, 0
            elif mov == "A": dx, dy = 0, -1
            elif mov == "D": dx, dy = 0, 1
            else:
                print("Movimiento inválido.")
                continue

            nuevo = (gato[0]+dx, gato[1]+dy)
            if laberinto[nuevo[0]][nuevo[1]] in [" ", "Q"]:
                laberinto[gato[0]][gato[1]] = " "
                gato = nuevo
                laberinto[gato[0]][gato[1]] = "G"
            else:
                print("¡Chocaste con una pared!")
                continue

            if raton == gato:
                mostrar_laberinto(laberinto)
                print("🐱 ¡Ganaste! Atrapaste al ratón 🐭")
                return

            # Turno de la IA (ratón)
            for _ in range(velocidad_raton):
                laberinto[raton[0]][raton[1]] = " "
                raton = mejor_movimiento(laberinto, raton, gato, quesos, True)
                laberinto[raton[0]][raton[1]] = "R"

                if raton in quesos:
                    print("🐭 El ratón agarró un queso 🧀, ahora es más rápido!")
                    quesos.remove(raton)
                    velocidad_raton += 1

                if raton == gato:
                    mostrar_laberinto(laberinto)
                    print("🐱 El gato atrapó al ratón 😼")
                    return
                if not quesos:
                    mostrar_laberinto(laberinto)
                    print("🐭 El ratón comió todos los quesos 🧀, ganaste como IA!")
                    return

        mostrar_laberinto(laberinto)

# -------------------------------
# SELECCIÓN DE NIVEL
# -------------------------------
print("=== RATÓN Y GATO 🐭🐱 ===")
for i, _ in enumerate(niveles):
    print(f"Nivel {i+1}")
nivel = int(input("Elige un nivel: ")) - 1
jugar([fila[:] for fila in niveles[nivel]])  # copiamos el laberinto