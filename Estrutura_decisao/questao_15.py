#Faça um algoritmo que leia um número e mostre se ele é divisível por 5 OU por 9.
#contexto
entrada = 0

#entrada
entrada = input("Digite um número: ")
entrada = int(entrada)

#processamento
if entrada % 5 == 0 or entrada % 9 == 0:
    print("O número é divisível por 5 ou por 9")
else:
    print("O número NÃO é divisível por 5 e nem por 9")
