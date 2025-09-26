"""Escribir un programa que pregunte por consola 
el precio de un producto en euros con dos 
decimales y muestre por pantalla
 el número de euros y el número de céntimos del precio introducido."""

precio = input("ingrese el precio del producto con dos decimales:")
euros, centimos = precio.split(".") 
print(f"euros: {euros}")
print(f"centimos: {centimos}")      
