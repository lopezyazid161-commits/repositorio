peso = float(input("Ingrese el peso en KG: "))
estatura = float(input("Ingrese la estatura en metros: "))

imc= peso / (estatura)^2

imcred = round(imc,2)

print(f"IMC: {imcred}")

if imc < 18.5: 
    print("Bajo de peso")

if imc < 25:
    print("Normal")

if imc < 30:
    print("Sobrepeso")

else:
    print("Obesidad")