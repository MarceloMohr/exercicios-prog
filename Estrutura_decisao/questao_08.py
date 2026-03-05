#Faça um algoritmo que leia três valores e indica quantos são pares e quantos são ímpares.

#contexto
num1 = 0
num2 = 0
num3 = 0
par = 0
impar = 0

#entrada
print("Vamos ver quantos Números par e impar tem")
print("----------------------------------")
num1 = input("Digite o Primeiro Número: ")
num1 = int(num1)
num2 = input("Digite o Segundo Número: ")
num2 = int(num2)
num3 = input("Digite o Terceiro Número: ")
num3 = int(num3)

#processamento
if num1 % 2 == 0:
    par += 1
else:
    impar += 1

if num2 % 2 == 0:
    par += 1
else:
    impar += 1

if num3 % 2 == 0:
    par += 1
else:
    impar += 1

#saida
print(f"A qauntidade de Números PAR é {par}")
print(f"A quantidade de Número IMPAR é {impar}")