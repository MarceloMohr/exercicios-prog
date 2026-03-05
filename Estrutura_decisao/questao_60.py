# Faça um algoritmo onde o usuário digita 3 notas e seu nome. O programa deverá calcular a média das notas e mostrar 
# seu nome e a média com a mensagem:
# • Inferior a 6,0 - Reprovado, faltou estudo!!!
# • 6,1 a 6,9 - Recuperação, pode melhorar
# • 7,0 a 8,0 - Aprovado, mas não ganha coxinha
# • 8,1 a 9,7 – "Aprovado!"
# • 9,8 a 10 - "Aprovado, levando a coxinha no final do semestre":-)"

#contexto
nome = ""
nota1 = 0 
nota2 = 0
nota3 = 0
soma = 0

#entrada
print("Calculo de notas !!!!")
print("------------------------")
nome = input("Informe seu nome: ")
nota1 = input("Digite sua primeira nota: ")
nota1 = float(nota1)
nota2 = input("Digite sua segunda nota: ")
nota2 = float(nota2)
nota3 = input("Digite sua terceira nota: ")
nota3 = float(nota3)

#processamento
soma = (nota1 + nota2 + nota3) / 3

if soma < 6:
    print(f"{nome} você foi Reprovado, faltou estudo!!!")
    print(f"Sua nota foi {soma:.2f}")
elif soma >= 6.1 and soma <= 6.9:
    print(f"{nome} você esta em Recuperação, pode melhorar")
    print(f"Sua nota foi {soma:.2f}")
elif soma >= 7.0 and soma <= 8.0:
    print(f"{nome} você esta Aprovado, mas não ganha coxinha")
    print(f"Sua nota foi {soma:.2f}")
elif soma >= 8.1 and soma <=9.7:
    print(f"{nome} você esta Aprovado!")
    print(f"Sua nota foi {soma:.2f}")
elif soma >= 9.8 and soma <= 10:
    print(f"{nome} Você esta Aprovado, levando a coxinha no final do semestre :-) ")
    print(f"Sua nota foi {soma:.2f}")