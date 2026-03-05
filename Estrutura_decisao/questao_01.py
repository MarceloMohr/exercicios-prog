#Questão 1. Faça um algoritmo que lê um número e verificar se ele é par ou é ímpar.
#contexto
calculo = 0 
numero = 0

#entrada
numero = input("Qual o número voce gostaria de saber se é PAR ou IMPAR? ")
numero = int(numero)

#processamento/saída
calculo = numero % 2
if calculo == 0:
    print(f"O Número {numero} é Par ") 
else:
    print(f"O Número {numero} é IMPAR")
