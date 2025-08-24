import os
import getpass

os.system("cls")
print("\n\t\tCREAR USUARIO Y CONTRASEÑA")

usuario = input("\n\tCREAR USUARIO: ")
contra = getpass.getpass("\n\tCREAR CONTRASEÑA: ")
contra1 = getpass.getpass("\n\tCONFIRMAR CONTRASEÑA: ")

if contra == contra1:
    os.system("cls")
    print("\n\tINICIAR SESION: ")

    usuario1 = input("\n\tUSUARIO: ")
    contra2 = getpass.getpass("\n\tCONTRASEÑA: ")

    if usuario == usuario1 and contra == contra2:
       while True:
        try:
            os.system("cls")
            print("\n\tAREA Y PERIMETRO DE FG: ")
            print("\n\n\t1.CUADRADO\n\n\t2.RECTANGULO\n\n\t3.ROMBO\n\n\t4.TRIANGULO ")
            opcion = int(input("\n\tEscoja una opcion: "))

            if(opcion == 1 ):
               os.system("cls")
               print("\n\n\tAREA Y PERIMETRO DEL CUADRADO")
               lado_cuadrado = int(input("\n\n\tMedida del lado del cuadrado"))
               perimetro_cuadrado = float(lado_cuadrado * 4)
               area_cuadrado = float(lado_cuadrado * lado_cuadrado)
               print("\n\nPERIMETRO", perimetro_cuadrado)
               print("\n\nAREA", area_cuadrado)
               os.system("PAUSE")

            elif(opcion == 2):
               os.system("cls")
               print("\n\n\tAREA Y PERIMETRO DEL RECTANGULO")
               base_rectangulo = int(input("\n\n\tMedida de la base del rectangulo: "))
               altura_rectangulo = int(input("\n\n\tMedida de la altura del rectangulo: "))
               perimetro_rectangulo = float(2 * (base_rectangulo + altura_rectangulo))
               area_rectangulo = float(base_rectangulo * altura_rectangulo)
               print("\n\nPERIMETRO", perimetro_rectangulo)
               print("\n\nAREA", area_rectangulo)
               os.system("PAUSE")

            elif(opcion == 3):
               os.system("cls")
               print("\n\n\tAREA Y PERIMETRO DEL ROMBO")
               diagonal_mayor = int(input("\n\n\tMedida de la diagonal MAYOR del rombo: "))
               diagonal_menor = int(input("\n\n\tMedida de la diagonal MENOR del rombo: "))
               lado_rombo = int(input("\n\n\tMedida del lado del rombo: "))
               perimetro_rombo = float(4 * lado_rombo)
               area_rombo = float((diagonal_mayor * diagonal_menor) / 2)
               print("\n\nPERIMETRO", perimetro_rombo)
               print("\n\nAREA", area_rombo)
               os.system("PAUSE")

            elif(opcion == 4):
               os.system("cls")
               print("\n\n\tAREA Y PERIMETRO DEL TRIANGULO")
               lado1_triangulo = int(input("\n\n\tMedida del lado del triangulo: "))
               lado2_triangulo = int(input("\n\n\tMedida del lado del triangulo: "))
               lado3_triangulo = int(input("\n\n\tMedida del lado del triangulo: "))
               base_triangulo = int(input("\n\n\tMedida de la base del triangulo: "))
               altura_triangulo = int(input("\n\n\tMedida de la altura del triangulo: "))
               perimetro_triangulo = float(lado1_triangulo + lado2_triangulo + lado3_triangulo)
               area_triangulo = float((base_triangulo * altura_triangulo) / 2)
               print("\n\nPERIMETRO", perimetro_triangulo)
               print("\n\nAREA", area_triangulo)
               os.system("PAUSE")
        except:
            os.system("cls")
            print("Error, debe de digitar solo el valor numerico de la opcion")
            os.system("pause")
        
    else:
        print("\n\tUSUARIO O CONTRASEÑA INCORRECTOS")
else:
    print("\n\tLAS CONTRASEÑAS NO COINCIDEN")

