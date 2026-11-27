import random
from robot import robot

def janken():

    maquina = robot()
    punts_jugador = 0
    punts_robot = 0
    rondes = 0

    print("\n--- PEDRA, PAPER, TISORA ---")

    # Selecció de la modalitat
    while True:
        print("1. Primer que arribi a 3 victòries")
        print("2. Al millor de 5 rondes")

        mode = input("Selecciona una modalitat: ")

        if mode == "1" or mode == "2":
            break
        else:
            print("Opció incorrecta.")

    # Bucle de la partida
    while True:
        jugador = input("Pedra, paper o tisora? ").lower()

        if jugador not in ["pedra", "paper", "tisora"]:
            print("Jugada incorrecta.")
            continue

        jugada_robot = maquina.playing()
        rondes += 1

        print("El robot ha escollit:", jugada_robot)

        if jugador == jugada_robot:
            print("Empat!")

        elif (
            (jugador == "pedra" and jugada_robot == "tisora")
            or (jugador == "paper" and jugada_robot == "pedra")
            or (jugador == "tisora" and jugada_robot == "paper")
        ):
            print("Has guanyat la ronda!")
            punts_jugador += 1

        else:
            print("El robot guanya la ronda!")
            punts_robot += 1

        print("Rondes:", rondes)
        print("Jugador:", punts_jugador)
        print("Robot:", punts_robot)

        # Comprovem si acaba la partida
        if mode == "1":
            if punts_jugador == 3 or punts_robot == 3:
                break

        elif mode == "2":
            if rondes == 5:
                break

    # Resultat final
    if punts_jugador > punts_robot:
        print("Has guanyat la partida!")

    elif punts_robot > punts_jugador:
        print("El robot guanya la partida...")

    else:
        print("La partida ha acabat en empat!")


def nana():

    numero_secret = random.randint(1, 100)
    intents = 0

    print("\n--- ENDEVINA EL NÚMERO ---")
    print("Endevina un número entre 1 i 100.")

    while True:

        entrada = input("Introdueix un número: ")

        if not entrada.isdecimal():
            print("Introdueix un número vàlid.")
            continue

        numero = int(entrada)

        if numero < 1 or numero > 100:
            print("El número ha d'estar entre 1 i 100.")
            continue

        intents += 1

        if numero > numero_secret:
            print("Massa alt!")

        elif numero < numero_secret:
            print("Massa baix!")

        else:
            print("Felicitats! Has endevinat el número!")
            print("Nombre d'intents:", intents)
            break