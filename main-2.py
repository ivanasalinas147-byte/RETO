#Erika Ivana Salinas Juarez
#00591111
#Ing. Tecnologias de la Informacion

import random

def asignar_dragones(num_caminos):
    """Asigna aleatoriamente dragones a cada par de cuevas por camino."""
    cuevas = []
    for _ in range(num_caminos):
        # Cueva 1 y Cueva 2 deben tener dragones distintos
        opciones = ["amable", "hambriento"]
        random.shuffle(opciones)
        cuevas.append({"Cueva 1": opciones[0], "Cueva 2": opciones[1]})
    return cuevas

def mostrar_caminos(cuevas):
    print("\n--- MAPA DEL REINO ---")
    for i, camino in enumerate(cuevas, 1):
        print(f"  Camino {i}:")
        print(f"    Cueva 1 -> dragon ???")
        print(f"    Cueva 2 -> dragon ???")
    print("----------------------\n")
    
def jugar(nombre):
    NUM_CAMINOS = 3  # Puedes cambiar este valor
    cuevas = asignar_dragones(NUM_CAMINOS)
    puntos = 0

    print(f"\n¡Bienvenido al Reino del Dragon, {nombre}!")
    mostrar_caminos(cuevas)

    for i, camino in enumerate(cuevas, 1):
        print(f"=== Camino {i} ===")
        print("Frente a ti hay dos cuevas. ¿Cual entras?")
        print("  1. Cueva 1")
        print("  2. Cueva 2")

        while True:
            eleccion = input("Tu eleccion (1 o 2): ").strip()
            if eleccion in ["1", "2"]:
                break
            print("Por favor ingresa 1 o 2.")
            
        cueva_elegida = f"Cueva {eleccion}"
        dragon = camino[cueva_elegida]

        if dragon == "amable":
            puntos += 100
            print(f"  ¡El dragon es AMABLE! Te regalo su tesoro. +100 puntos")
            print(f"  Puntos acumulados: {puntos}\n")
        else:
            puntos_perdidos = 100
            print(f"  ¡El dragon es HAMBRIENTO! Te comio...")
            print(f"  {nombre} ha perdido. Puntos perdidos: {puntos_perdidos}\n")
            return False, puntos

    # Gano todos los caminos
    print(f"¡Felicidades, {nombre}! ¡Completaste todos los caminos!")
    print(f"Puntos totales acumulados: {puntos}\n")
    return True, puntos
def main():
    print("============================")
    print("   EL REINO DEL DRAGON")
    print("============================")

    nombre = input("Ingresa tu nombre: ").strip()
    if not nombre:
        nombre = "Jugador"

    while True:
        jugar(nombre)

        print("¿Deseas jugar de nuevo?")
        print("  1. Si")
        print("  2. No")
        opcion = input("Tu eleccion (1 o 2): ").strip()
        if opcion != "1":
            print(f"\nHasta pronto, {nombre}. ¡Que vivas grandes aventuras!")
            break
        print("\nReiniciando el juego... ¡Los dragones cambian de cueva!\n")

if __name__ == "__main__":
    main()