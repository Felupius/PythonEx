# 13. Leia duas notas e informe se o aluno está aprovado (>7) ou reprovado.

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if (media > 7):
    print("Aprovado!")
else:
    print("Reprovado!")
