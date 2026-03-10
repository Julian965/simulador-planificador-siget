import time
from collections import deque

class Proceso:

    def __init__(self, nombre, tiempo_irrupcion, prioridad, tamaño_datos):
        self.nombre = nombre
        self.tiempo_irrupcion = tiempo_irrupcion
        self.tiempo_restante = tiempo_irrupcion
        self.prioridad = prioridad
        self.tamaño_datos = tamaño_datos
        self.estado = "Nuevo"
        self.tiempo_espera = 0
        self.tiempo_retorno = 0

    def cambiar_estado(self, estado):
        self.estado = estado
        print(f"{self.nombre} -> {estado}")


def mostrar_tabla(procesos):

    print("\nTABLA DE PROCESOS")
    print("Proceso | Tiempo | Prioridad | Tamaño datos")
    print("---------------------------------------------")

    for p in procesos:
        print(f"{p.nombre} | {p.tiempo_irrupcion} | {p.prioridad} | {p.tamaño_datos}")

    print("\n")


# FIFO
def fifo(procesos):

    print("\n===== ALGORITMO FIFO =====\n")

    tiempo = 0

    for p in procesos:

        p.cambiar_estado("Listo")
        p.cambiar_estado("En ejecución")

        for i in range(p.tiempo_irrupcion):

            print(f"{p.nombre} ejecutándose...")
            time.sleep(0.5)
            tiempo += 1

        p.tiempo_retorno = tiempo
        p.tiempo_espera = p.tiempo_retorno - p.tiempo_irrupcion

        p.cambiar_estado("Terminado")

    mostrar_metricas(procesos)


# ROUND ROBIN
def round_robin(procesos, quantum=2):

    print("\n===== ALGORITMO ROUND ROBIN =====\n")

    cola = deque(procesos)
    tiempo = 0

    for p in cola:
        p.cambiar_estado("Listo")

    while cola:

        proceso = cola.popleft()

        proceso.cambiar_estado("En ejecución")

        ejecucion = min(quantum, proceso.tiempo_restante)

        for i in range(ejecucion):
            print(f"{proceso.nombre} ejecutándose...")
            time.sleep(0.5)
            tiempo += 1

        proceso.tiempo_restante -= ejecucion

        if proceso.tiempo_restante > 0:

            proceso.cambiar_estado("Listo")
            cola.append(proceso)

        else:

            proceso.tiempo_retorno = tiempo
            proceso.tiempo_espera = proceso.tiempo_retorno - proceso.tiempo_irrupcion
            proceso.cambiar_estado("Terminado")

    mostrar_metricas(procesos)


# PRIORIDAD
def prioridad(procesos):

    print("\n===== ALGORITMO PRIORIDAD =====\n")

    procesos_ordenados = sorted(procesos, key=lambda x: x.prioridad)

    tiempo = 0

    for p in procesos_ordenados:

        p.cambiar_estado("Listo")
        p.cambiar_estado("En ejecución")

        for i in range(p.tiempo_irrupcion):

            print(f"{p.nombre} ejecutándose...")
            time.sleep(0.5)
            tiempo += 1

        p.tiempo_retorno = tiempo
        p.tiempo_espera = p.tiempo_retorno - p.tiempo_irrupcion

        p.cambiar_estado("Terminado")

    mostrar_metricas(procesos)


def mostrar_metricas(procesos):

    print("\nMÉTRICAS DE PLANIFICACIÓN")
    print("Proceso | Espera | Retorno")
    print("--------------------------")

    total_espera = 0
    total_retorno = 0

    for p in procesos:

        print(f"{p.nombre} | {p.tiempo_espera} | {p.tiempo_retorno}")

        total_espera += p.tiempo_espera
        total_retorno += p.tiempo_retorno

    print("\nPromedio espera:", total_espera / len(procesos))
    print("Promedio retorno:", total_retorno / len(procesos))


def crear_procesos():

    p1 = Proceso("P1", 5, 1, 200)
    p2 = Proceso("P2", 3, 3, 100)
    p3 = Proceso("P3", 4, 2, 150)

    return [p1, p2, p3]


def menu():

    print("\nSIMULADOR DE PLANIFICADOR DE CPU - SIGET\n")

    print("1. FIFO")
    print("2. Round Robin")
    print("3. Prioridad")

    return input("Seleccione algoritmo: ")


def main():

    procesos = crear_procesos()

    mostrar_tabla(procesos)

    opcion = menu()

    if opcion == "1":
        fifo(procesos)

    elif opcion == "2":
        round_robin(procesos)

    elif opcion == "3":
        prioridad(procesos)

    else:
        print("Opción inválida")


if __name__ == "__main__":
    main()