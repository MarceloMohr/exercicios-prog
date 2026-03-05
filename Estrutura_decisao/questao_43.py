#Faça um algoritmo onde o usuário digita sua idade e retorna se ele é maior de idade,
#se é menor de idade ou se tem mais de 65 anos

#contexto
idade = 0

#entrada 
idade = input("Digite sua Idade para saber a Faixa Etária: ")
idade = int(idade)

#processamento
if idade >= 0:
    if idade >= 0 and idade < 17:
        print(f"Sua idade é de {idade} anos e você é MENOR DE IDADE") 
    elif idade >= 18 and idade < 65:
        print(f"Sua idade é de {idade} anos e você é MAIOR DE IDADE") 
    elif idade >= 65: 
        print(f"Sua idade é de {idade} anos e você é IDOSO")
else:
    print("Idade Incorreta")