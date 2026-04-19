Monto = float(input('ingrese el monto de la compra S/ : '))
dsct= 0

if Monto >= 100 :
    dsct = 100*0.10

total = Monto - dsct

print(f"Descuento aplicado: S/. {round(dsct,2)}")
print(f"Total a pagar : S/. {round(total,2)}")