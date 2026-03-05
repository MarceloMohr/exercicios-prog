#Um mercado está vendendo frutas com a seguinte tabela de preços:

#contexto
morango = 0
maca = 0
entrada = 0
calculo = 0
soma = 0
total_morango = 0
total_maca = 0

print("fruteira")
print("------------------------------------")
print("Morango ate 5kg valor R$5.00 ")
print("Morango a cima de 5kg valor R$4.00")
print("Maçã ate 5kg valor R$3.00 ")
print("Maçã a cima de 5kg valor R$2.00")

#entrada
morango = input("Informe a quantidade de morango em (Kg): ")
morango = float(morango)
maca = input("Informe a quantidade de maçã em (Kg): ")
maca = float(maca)




#processamento

soma = maca + morango
calculo = (maca * 2) + (morango * 4)

if soma >= 8 or calculo >= 35:
    print("desconto 20%") 
if morango > 0 and morango < 5:
    calculo = morango * 5
    print("sem desconto morango")
elif maca > 0 and maca < 5:
    calculo = maca * 3
    print("sem desconto maçã")
elif morango >= 5:
    calculo = morango * 4
    print("desconto morango para R$4,00")
elif maca >= 5:
    calculo = maca * 2
    print("desconto maçã para R$2,00")
