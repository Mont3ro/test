import os

def limpiar_pantalla():
    os.system("cls")

def menu():
    while True:
        try:
            print("1. Saludar")
            print("2. Despedirse")
            print("3. Salir")
            opcion = int(input("Seleccione una opción: "))
            match opcion:
                case 1:
                    print("¡Hola! ¿Cómo estás?")
                case 2:
                    print("¡Adiós! Que tengas un buen día.")
                case 3:
                    print("¡Hasta luego!")
                    break
                case _:
                    print("Opción no válida. Por favor, seleccione una opción del 1 al 3.")
        except ValueError:
            print("Error: Ingrese un número válido.")

if __name__ == "__main__":
    limpiar_pantalla()
    menu()