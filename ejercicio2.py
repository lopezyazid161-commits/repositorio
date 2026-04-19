print("--- Menu de operaciones ---")
print("1. Area del circulo ")
print("2. Area del cuadrado ")
print("3. Area del triangulo ")
print("4. Salir del programa")

opcion = int(input("Seleccione una opcion del (1-4):  ") )

match opcion:
    case 1:
        print("Elejiste el circulo")
        print("Area del circulo: p * r^2")

    case 2:
        print("Elejiste el cuadrado")
        print("Area del cuadrado : lado^2")

    case 3:
        print ("Elejiste el triangulo")
        print("Area del triangulo: (base * altura)/2")

    case 4:
        print("Saliendo del programa...")

    case _:
        print("Opcion invalida. Introduce un nuero del 1 al 4")