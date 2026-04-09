# 6. Leia idade e classifique: criança (<13), adulto (13-59), idoso (>=60).

idade = int(input("Digite a idade: "))

if (idade < 13):
    print("Criança")
elif (idade < 60):
    print("Adulto")
else:
    print("Idoso")

