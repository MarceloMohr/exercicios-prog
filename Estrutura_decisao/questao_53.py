#Faça um algoritmo que leia o número de gols marcados pelo Grêmio e número de
#gols marcados pelo Inter em um Grenal. Mostre na tela o nome do vencedor e quantos gols o time
#vencedor fez a mais. Caso não haja vencedor, mostre na tela o total de gols de cada time com a
#mensagem: EMPATE

#contexto
total_gol = 0
gremio = 0 
inter = 0
vencedor = ""
diferenca_gol = 0
empate = 0

#entrada
gremio = input("Quantidade de gols do GRÊMIO: ")
gremio = int(gremio)
inter = input("Quantidade de gols do Inter: ")
inter = int(inter)

if gremio < 0 or inter < 0:
    print("Valores Invalidos")
elif gremio > inter:
    total_gol = gremio - inter
    print(f"O vencedor é o GRÊMIO com uma diferença de {total_gol} gol(s)")
elif inter > gremio:
    total_gol = inter - gremio
    print(f"O vencedor é o INTER com uma diferença de {total_gol} gol(s)")
elif gremio == inter:
    print("EMPATE")
    print(f"GRÊMIO: {gremio} gol(s) ")
    print(f"INTER: {inter} gol(s)")
