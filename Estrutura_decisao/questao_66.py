# Em uma loja de DVDs existem 4 tipos de preços que estão associados a cores. Assim, os DVDs que ficam expostos não são 
#  por preços e sim por cores. Faça um algoritmo que a partir da entrada da cor, o programa mostra o preço. 
# Então o usuário poderá indicar quantos DVDs quer levar. Ao final, mostrar a quantidade de DVDs que o usuário irá levar,
#  qual o valor do DVD de acordo com a cor e o valor total que o usuário irá pagar.
# A tabela de cores x preços:

#contexto
azul = 10.00
rosa = 25.00
verde = 35.00
vermelho = 50.00
entrada = ""
quantidade = 0
calculo = 0

#processamento
entrada = input("Digite a cor: ").upper()
quantidade = input("Digite a quantidade: ")

if entrada == "AZUL":    
    quantidade = int(quantidade)
    calculo = azul * quantidade
elif entrada == "ROSA":
    quantidade = int(quantidade)
    calculo = rosa * quantidade
elif entrada == "VERDE":
    quantidade = int(quantidade)
    calculo = verde * quantidade 
elif entrada == "VERMELHO":
    quantidade = int(quantidade)
    calculo = vermelho * quantidade
else:
    print("Cor nao cadastrada")
print(f"A quantidade é {quantidade} {entrada} total R${calculo:.2f} ")

