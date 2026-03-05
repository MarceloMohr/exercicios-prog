#Faça um algoritmo que ao entrar com a sigla do estado, retorna uma das mensagens:  
# RS – gaúcho 
# RJ – carioca 
# SP – paulista 
# MG – mineiro 
# Outros estados

#contexto
estado = ""

#entrada
estado = input("Digite a sigla do Estado: ").upper()

#processamento
if estado == "RS":
    print("GAÚCHO")
elif estado == "RJ":
    print("CARIOCA")
elif estado == "SP":
    print("PAULISTA")
elif estado == "MG":
    print("MINEIRO")
else:
    print("Outro Estado")


