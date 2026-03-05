#contexto 
idade = 0
peso = 0
jejum = "True"
pode_doar = True

#entrada
print("Vamos verificar se você pode ser um doador(a) de sangue")
print("--------------------------")
idade = input("Informe sua Idade: ")
idade = int(idade)
peso = input("Informe se Peso: ")
peso = float(peso)
jejum = input("Você está em jejum? [S:N] ").upper()



if idade < 18 or idade > 67:
    print("Recusado por Idade")
    pode_doar = False
if peso < 50:
    print("Recusado por Peso")
    pode_doar = False
if jejum == "N":
    print("Recusado por Jejum")
    pode_doar = False
if pode_doar:
    print("Você esta apto a doar")


#tem que fazer todos com if ao inves do elif e else. Pois eles iram interfirir nos prints.


