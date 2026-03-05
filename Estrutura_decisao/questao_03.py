#Questão3.Faça um algoritmo que leia um número e mostrar se ele é positivo, negativo ou igual a zero.
#contexto
positivo = 0
negativo = 0
zero = 0

#entrada
entrada = input("informe um número para saber se é positivo, negativo ou igual a zero. ")
entrada = int(entrada)

#processameto/saída
if entrada > 0:
    print(f"O Número {entrada} é POSITIVO")
elif entrada == 0:
    print(f"O Número {entrada} é igual a ZERO")
else:
    print(f"O número {entrada} é negativo")