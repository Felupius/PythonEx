# 16. Crie um programa que leia nome, idade e salário e informe se a pessoa pode financiar um carro (idade 18 e salário >2000).

nome = input("Digite o nome: ")
idade = int(input("Digite a idade: "))
salario = float(input("Digite o salário: "))

if (idade >= 18 and salario > 2000):
    print(f"{nome}, você pode financiar o carro.")
else:
    print(f"{nome}, você NÃO pode financiar o carro.")
