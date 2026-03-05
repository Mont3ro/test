import os
from saludo import saludo
from despedida import despedida
from trabajando import trabajando

def limpiar_pantalla():
    os.system("cls")

def menu():
    while True:
        try:
            print("1. Saludar")
            print("2. Despedirse")
            print("3. Trabajar")
            print("4. Salir")
            opcion = int(input("Seleccione una opción: "))
            match opcion:
                case 1:
                    limpiar_pantalla()
                    print(saludo())
                case 2:
                    limpiar_pantalla()
                    print(despedida())
                case 3:
                    limpiar_pantalla()
                    print(trabajando())
                case 4:
                    print("¡Hasta luego!")
                    break
                case _:
                    print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")
        except ValueError:
            print("Error: Ingrese un número válido.")



if __name__ == "__main__":
    limpiar_pantalla()
    menu()