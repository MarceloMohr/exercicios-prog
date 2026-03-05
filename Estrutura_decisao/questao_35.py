#Todo restaurante, embora por lei não possa obrigar o cliente a pagar, cobra 10%
# para o garçom. Faça um algoritmo que calcula o valor gasto em bebida e o valor gasto em comida
#de um cliente. Ao final do cálculo, mostre o valor gasto pelo cliente com as despesas no
#restaurante indicando 1) valor total e 2) valor total + gorjeta do garçom.

#contexto 
bebida = 0
comida = 0
opcao = ""
total = 0
total_garcon = 0
opcao = 0

#entrada
bebida = input("Qual o valor gasto em Bebidas: ")
bebida = float(bebida)
comida = input("Qual o valor gasto em Comida: ")
comida = float(comida)
opcao = input("Digite  [1] para valor total e [2] valor total + gorjeta do garçom. ")

#processamento 
total = comida + bebida
total_garcon = total * 1.10

if opcao == "1":
    print(f"O valor Total de comida e bebida foi de R${total:.2f}")
elif opcao == "2":
     print(f"O valor Total foi de R${total:.2f} + 10% Garçom. VALOR TOTAL: R${total_garcon:.2f}")
else:
     print("Opção Invalida")