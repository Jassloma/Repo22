#este es el ejercicio 8
cantidad = float(input("Ingrese la cantidad que desea invertir "))
anual = float(input("Ingrese el porcentaje anual que desea invertir que desea invertir "))
interes = float(input("Ingrese lo años que desea invertir " ))
print ("Capital final: " + str(round(cantidad * (anual / 100 + 1) ** interes, 2 )))