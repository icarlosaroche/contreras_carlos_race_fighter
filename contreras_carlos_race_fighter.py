# Proyecto Final – Juego en Python
# Nombre: Carlos Contreras
# Juego: Race Fighter
# Fecha: 25/10/2025
# Carrera: Ingeniería en Sistemas

import random
import os
import time

# ==================== CONFIGURACIÓN DEL JUEGO ====================
ANCHO_PISTA = 5
ALTO_PISTA = 10
OBSTACULO = "💥"
JUGADOR = "🏎️"
ARCHIVO_PUNTAJES = "puntajes.txt"

# ==================== FUNCIONES PRINCIPALES ====================

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")

def mostrar_menu():
    limpiar_pantalla()
    print("╔══════════════════════════╗")
    print("║      🚗 RACE FIGHTER     ║")
    print("╠══════════════════════════╣")
    print("║ 1. Iniciar partida       ║")
    print("║ 2. Reglas del juego      ║")
    print("║ 3. Ver puntaje máximo    ║")
    print("║ 4. Salir                 ║")
    print("╚══════════════════════════╝")

def mostrar_reglas():
    limpiar_pantalla()
    print("""
═══════════════════════════════════════
               REGLAS DEL JUEGO
═══════════════════════════════════════
- Mueve tu auto con las teclas:
    👉 a = izquierda
    👉 d = derecha
    👉 Enter = quedarse quieto
- Esquiva los obstáculos 💥
- Cada turno que sobrevives ganas 1 punto.
- ¡Si chocas, el juego termina!
═══════════════════════════════════════
""")
    input("Presiona Enter para volver al menú...")

def inicializar_pista():
    return [[" " for _ in range(ANCHO_PISTA)] for _ in range(ALTO_PISTA)]

def mostrar_pista(pista, puntaje):
    limpiar_pantalla()
    print(f"Puntaje: {puntaje}")
    print("╔" + "══" * ANCHO_PISTA + "╗")
    for fila in pista:
        print("║" + "".join(f"{c} " for c in fila) + "║")
    print("╚" + "══" * ANCHO_PISTA + "╝")

def mover_jugador(pos, direccion):
    if direccion == "a" and pos > 0:
        pos -= 1
    elif direccion == "d" and pos < ANCHO_PISTA - 1:
        pos += 1
    return pos

def generar_obstaculo():
    fila = [" " for _ in range(ANCHO_PISTA)]
    col = random.randint(0, ANCHO_PISTA - 1)
    fila[col] = OBSTACULO
    return fila

def actualizar_pista(pista):
    pista.pop()
    pista.insert(0, generar_obstaculo())
    return pista

def verificar_colision(pista, pos_jugador):
    return pista[-1][pos_jugador] == OBSTACULO

def guardar_puntaje(puntaje):
    try:
        with open(ARCHIVO_PUNTAJES, "a") as f:
            f.write(str(puntaje) + "\n")
    except:
        pass

def obtener_puntaje_maximo():
    try:
        with open(ARCHIVO_PUNTAJES, "r") as f:
            puntajes = [int(line.strip()) for line in f.readlines() if line.strip().isdigit()]
            if puntajes:
                return max(puntajes)
    except:
        return 0
    return 0

def mostrar_puntaje_maximo():
    limpiar_pantalla()
    maximo = obtener_puntaje_maximo()
    print("═══════════════════════════════════════")
    print("     🏁 PUNTAJE MÁS ALTO 🏁")
    print(f"     Mejor puntaje registrado: {maximo}")
    print("═══════════════════════════════════════")
    input("Presiona Enter para volver al menú...")

# ==================== LÓGICA DEL JUEGO ====================

def jugar():
    pista = inicializar_pista()
    pos_jugador = ANCHO_PISTA // 2
    puntaje = 0
    jugando = True

    while jugando:
        pista = actualizar_pista(pista)

        # Verificar colisión ANTES de colocar el jugador
        if verificar_colision(pista, pos_jugador):
            mostrar_pista(pista, puntaje)
            print("\n💥 ¡Chocaste! Fin del juego.")
            print(f"🏁 Tu puntaje final: {puntaje}")
            guardar_puntaje(puntaje)
            input("Presiona Enter para volver al menú...")
            break

        # Colocar jugador
        pista[-1][pos_jugador] = JUGADOR

        mostrar_pista(pista, puntaje)

        movimiento = input("Mover izquierda(a), derecha(d) o nada(Enter): ").lower()
        if movimiento in ["a", "d"]:
            pos_jugador = mover_jugador(pos_jugador, movimiento)

        puntaje += 1

        # Dificultad progresiva: el tiempo se reduce con el puntaje
        velocidad = max(0.05, 0.25 - puntaje * 0.01)
        time.sleep(velocidad)

# ==================== MENÚ PRINCIPAL ====================

def menu_principal():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-4): ")
        if opcion == "1":
            jugar()
        elif opcion == "2":
            mostrar_reglas()
        elif opcion == "3":
            mostrar_puntaje_maximo()
        elif opcion == "4":
            limpiar_pantalla()
            print("Gracias por jugar 🚗💨 ¡Hasta la próxima!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")
            time.sleep(1)

# ==================== EJECUCIÓN ====================
menu_principal()
