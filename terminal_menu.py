while True:
    print("--- RATA QUE BRINCA -------")
    print("")
    print("1. JUGAR")
    print("2. SALIR")
    print("")
    choice = input("Seleccione una opción: ")

    if choice == "1":
        print("Iniciando el juego...")
        break
    elif choice == "2":
        print("Saliendo del juego...")
        exit()
    else:
        print("Opción inválida. Por favor, seleccione 1 o 2.")  
        

if __name__ == "__main__":
    pass
