# Programa para calcular el área y el perimetro de un circulo

# Librerias
import math

#-----
#input
#-----

print("                              ")
print(" Área y perimetro del círculo")
print("                              ")


r=int(input("Digite el valor del radio: "))


#----------
#processing
#----------
a=math.pi*r**2
P=2*math.pi*r


#------
#output
#------ 
print("                  ")                                                            
print("    Resultados    ")
print("                  ")
print("El área del circulo es: " +str(a)+ " metros cuadrados")
print("                                                     ")
print("El perímetro del círculo es: " +str(P)+" metros")





