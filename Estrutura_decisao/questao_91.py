#Faça um algoritmo que leia 5 notas obtidas por um aluno em 5 avaliações. Calcule a média usando a seguinte equação: • Média = ( N1 + N2 + N3 + N4 + N5) / 5. A seguir mostre a média e a situação do aluno baseado na tabela: 

#contexto
n1 = 0
n2 = 0
n3 = 0
n4 = 0 
n5 = 0
media = 0

#entrada
print("Vamos saber as notas do Aluno em qual situação ele(a) esta")
print("--------------------------------------")
n1 = input("Digite a Primeira nota: ")
n1 = float(n1)
n2 = input("Digite a Segunda nota: ")
n2 = float(n2)
n3 = input("Digite a Terceira nota: ")
n3 = float(n3)
n4 = input("Digite a Quarta nota: ")
n4 = float(n4)
n5 = input("Digite a Quinta nota: ")
n5 = float(n5)

#processamento
media = ( n1 + n2 + n3 + n4 + n5) / 5

if 0.1 <= media <= 2:
    print("Nota PÉSSIMA")
elif 2.1 <= media <= 4:
    print("MUITO RUIM")
elif 4.1 <= media <= 6:
    print("Nota de quem NÃO ESTUDOU O SUFICIENTE")
elif 6.1 <= media <= 7:
    print("Nota NO LIMITE")
elif 7.1 <= media <= 8:
    print("Nota BOA, pode melhorar")
elif 8.1 <= media <= 9:
    print("Nota MUITO BOA!")
elif 9.1 <= media <= 9.7:
    print("Nota QUASE EXCELENTE")
elif media >= 9.8:
    print("Nota na DISPUTA PELA COXINHA! :-)")
else:
    print("Nota fora da tabela")

