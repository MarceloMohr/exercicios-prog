#Elabore um algoritmo que indique se o número digitado está entre o intervalo 20 e 30, 50 e 60 ou está fora desses intervalos.
#contexto 


#entrada
entrada = input("digite um numero para saber em qual intervalo númerico ele esta: ")
entrada = int(entrada)

#Processamento
if entrada >= 20 and entrada <= 30:
    print(f"O número {entrada} esta no intervalo 20 e 30")
elif entrada >= 50 and entrada <= 60:
    print(f"O número {entrada} esta no intervalo 50 e 60")
else:
    print(f"O número {entrada} está fora do intervalos.")