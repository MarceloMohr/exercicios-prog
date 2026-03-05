#A prefeitura de Porto Alegre abriu uma linha de crédito para os funcionários estatutários. O valor máximo da prestação não poderá ultrapassar 30% do salário bruto. Elabore um algoritmo que permita entrar com o salário bruto e o valor da prestação e informar se o empréstimo pode ou não ser concedido. 

#contexto
salario = 0
prestacao = 0
limite = 0

#entrada
print("Vamos verificar se vai ser permitido o empréstimo")
print("----------------------------------------")
salario = input("Digite o salário bruto: ")
salario = float(salario)
prestacao = input("Digite o valor da prestação: ")
prestacao = float(prestacao)

#processamneto
limite = salario * 0.30

if prestacao <= limite:
    print("Empréstimo aprovado")
else:
    print("Empréstimo NÃO aprovado")
