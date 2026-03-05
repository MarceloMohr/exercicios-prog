#Faça um algoritmo onde o usuário digita um verbo no infinitivo e de acordo com o verbo, é mostrado a mensagem:
#• verbo não está no infinitivo
#• verbo da 1a. Conjugação
#• verbo da 2a. Conjugação
#• verbo da 3a. Conjugação

#contexto
verbo = ""
verificacao = "" 

#entrada
verbo = input("Digite um verbo no infinitivo para saber em qual conjugação esta: ").upper()

#processamento/saida
verificacao = verbo[-2::]
if verificacao == "AR":
    print(f"A palavra {verbo} termina em {verificacao} e esta no verbo da 1ª Conjugação")
elif verificacao == "ER":
    print(f"A palavra {verbo} termina em {verificacao} e esta no verbo da 2ª Conjugação")
elif verificacao == "IR":
    print(f"A palavra {verbo} termina em {verificacao} e esta no verbo da 3ª Conjugação")
else:
    print("Verbo não está no infinitivo")
